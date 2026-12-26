"""Photoreal night desk for Blender (bpy): lamp, prints, printed page, magnifier, typewriter that really types, phone, one camera path.
1 unit = 10 cm. render.py runs this file; see README.md. For a new story change EV (beat times), CAM (camera), state() (lights, screens) and drop() (falling prints)."""
import bpy,bmesh,math,sys,os,time,random
from mathutils import Vector,Quaternion,Euler,Matrix
import numpy as np
from scipy.interpolate import PchipInterpolator,CubicSpline
H=os.path.dirname(os.path.abspath(__file__))+'/'; A=os.path.abspath(os.environ.get('WORK','.'))+'/'; N=A+'maps/'   # WORK holds tex/, t2/, fonts/, maps/ (see README.md)
random.seed(3)
bpy.ops.wm.read_factory_settings(use_empty=True); sc=bpy.context.scene; col=sc.collection
def img(p,data=False):
    i=bpy.data.images.load(p,check_existing=True)
    if data: i.colorspace_settings.name='Non-Color'
    return i
class M:   # tiny principled-material helper
    def __init__(s,name,**k):
        s.m=bpy.data.materials.new(name); s.m.use_nodes=True; s.t=s.m.node_tree; s.b=next(n for n in s.t.nodes if n.type=='BSDF_PRINCIPLED'); s.set(**k)
    def set(s,**k):
        for a,v in k.items():
            n={'color':'Base Color','rough':'Roughness','metal':'Metallic','coat':'Coat Weight','coatr':'Coat Roughness','trans':'Transmission Weight','ior':'IOR','emis':'Emission Strength','ecol':'Emission Color','spec':'Specular IOR Level','sss':'Subsurface Weight','sheen':'Sheen Weight'}[a]
            s.b.inputs[n].default_value=(*v,1) if isinstance(v,tuple) and len(v)==3 else v
    def n(s,t,**k):
        x=s.t.nodes.new(t)
        for a,v in k.items(): setattr(x,a,v)
        return x
    def l(s,a,b): s.t.links.new(a,b)
    def tex(s,i,out='Base Color'):
        x=s.n('ShaderNodeTexImage',image=i,extension='EXTEND'); s.l(x.outputs[0],s.b.inputs[out]); return x
    def nrm(s,f,scale,strength,coord='Object'):
        c=s.n('ShaderNodeTexCoord'); mp=s.n('ShaderNodeMapping'); mp.inputs['Scale'].default_value=(scale,)*3
        x=s.n('ShaderNodeTexImage',image=img(N+f,True),projection='BOX',projection_blend=.3) if coord=='Object' else s.n('ShaderNodeTexImage',image=img(N+f,True))
        k=s.n('ShaderNodeNormalMap'); k.inputs[0].default_value=strength
        s.l(c.outputs[coord],mp.inputs[0]); s.l(mp.outputs[0],x.inputs[0]); s.l(x.outputs[0],k.inputs[1]); s.l(k.outputs[0],s.b.inputs['Normal']); return s
def add(name,me,mat=None,loc=(0,0,0),rot=(0,0,0),par=None,smooth=True):
    o=bpy.data.objects.new(name,me); o.location=loc; o.rotation_euler=rot; col.objects.link(o)
    if mat: me.materials.append(mat.m)
    if par: o.parent=par
    if smooth and hasattr(me,'polygons'): me.polygons.foreach_set('use_smooth',[True]*len(me.polygons))
    return o
def bm2(f):
    b=bmesh.new(); f(b); me=bpy.data.meshes.new('m'); b.to_mesh(me); b.free(); return me
def box(name,size,mat,loc,rot=(0,0,0),par=None,bev=.02,seg=3):
    def f(b):
        bmesh.ops.create_cube(b,size=1); bmesh.ops.scale(b,vec=size,verts=b.verts)
        if bev: bmesh.ops.bevel(b,geom=b.edges[:],offset=bev,segments=seg,profile=.5,affect='EDGES')
    o=add(name,bm2(f),mat,loc,rot,par); return o
def cyl(name,r,h,mat,loc,rot=(0,0,0),par=None,r2=None,seg=48,bev=.012,cap=True):
    def f(b):
        bmesh.ops.create_cone(b,cap_ends=cap,segments=seg,radius1=r,radius2=r if r2 is None else r2,depth=h)
        if bev and cap: bmesh.ops.bevel(b,geom=[e for e in b.edges if len(e.link_faces)==2 and e.calc_face_angle(0)>.9],offset=bev,segments=2,affect='EDGES')
    return add(name,bm2(f),mat,loc,rot,par)
def torus(R,r,mat,loc,rot=(0,0,0),par=None,s1=48,s2=12):
    me=bpy.data.meshes.new('t'); v=[];fa=[]
    for i in range(s1):
        a=2*math.pi*i/s1
        for j in range(s2):
            c=2*math.pi*j/s2; v.append(((R+r*math.cos(c))*math.cos(a),(R+r*math.cos(c))*math.sin(a),r*math.sin(c)))
            fa.append((i*s2+j,((i+1)%s1)*s2+j,((i+1)%s1)*s2+(j+1)%s2,i*s2+(j+1)%s2))
    me.from_pydata(v,[],fa); return add('torus',me,mat,loc,rot,par)
def sheet(name,w,h,mat,zf,loc,rot,nx=48,ny=64,thick=.006,shape=None):
    v=[];uv=[];fa=[]
    for j in range(ny+1):
        for i in range(nx+1):
            u,t=i/nx,j/ny; x,y=(u-.5)*w,(t-.5)*h
            v.append(shape(u,t,x,y) if shape else (x,y,zf(u,t))); uv.append((u,t))
    for j in range(ny):
        for i in range(nx): a=j*(nx+1)+i; fa.append((a,a+1,a+nx+2,a+nx+1))
    me=bpy.data.meshes.new(name); me.from_pydata(v,[],fa); L=me.uv_layers.new()
    for l in me.loops: L.data[l.index].uv=uv[l.vertex_index]
    o=add(name,me,mat,loc,rot); m=o.modifiers.new('s','SOLIDIFY'); m.thickness=thick; m.offset=-1; return o
def light(kind,e,size,loc,tgt,colr,spot=None,blend=1):
    l=bpy.data.lights.new('L',kind); l.energy=e; l.color=colr
    if kind=='AREA': l.size=size
    else: l.shadow_soft_size=size
    if spot: l.spot_size=math.radians(spot); l.spot_blend=blend
    o=bpy.data.objects.new('L',l); o.location=loc; o.rotation_euler=(Vector(tgt)-Vector(loc)).to_track_quat('-Z','Y').to_euler(); col.objects.link(o); return l
# ---------------- materials
def wood():
    m=M('wood',rough=.5,coat=.06,coatr=.35); c=m.n('ShaderNodeTexCoord'); mp=m.n('ShaderNodeMapping'); mp.inputs['Scale'].default_value=(.16,2.1,2.1)
    m.l(c.outputs['Object'],mp.inputs[0])
    def noi(s,d,r,dist=0):
        n=m.n('ShaderNodeTexNoise'); n.inputs['Scale'].default_value=s; n.inputs['Detail'].default_value=d; n.inputs['Roughness'].default_value=r; n.inputs['Distortion'].default_value=dist; m.l(mp.outputs[0],n.inputs['Vector']); return n
    big=noi(1.3,6,.62,1.4); fine=noi(16,8,.7,.2); pore=noi(46,3,.6)
    r=m.n('ShaderNodeValToRGB'); e=r.color_ramp.elements; e[0].position=.3; e[0].color=(.010,.0066,.0046,1); e[1].position=.72; e[1].color=(.070,.039,.0235,1); x=e.new(.52); x.color=(.034,.0185,.0112,1)
    mx=m.n('ShaderNodeMix',data_type='FLOAT'); mx.inputs[0].default_value=.42; m.l(big.outputs[0],mx.inputs[2]); m.l(fine.outputs[0],mx.inputs[3]); m.l(mx.outputs[0],r.inputs[0]); m.l(r.outputs[0],m.b.inputs['Base Color'])
    rr=m.n('ShaderNodeMapRange'); rr.inputs[3].default_value=.44; rr.inputs[4].default_value=.72; m.l(fine.outputs[0],rr.inputs[0]); m.l(rr.outputs[0],m.b.inputs['Roughness'])
    bp=m.n('ShaderNodeBump'); bp.inputs['Strength'].default_value=.22; bp.inputs['Distance'].default_value=.02; m.l(pore.outputs[0],bp.inputs['Height']); m.l(bp.outputs[0],m.b.inputs['Normal']); return m
WOOD=wood()
CHROME=M('chrome',color=(.78,.76,.72),metal=1.,rough=.16); STEEL=M('steel',color=(.42,.41,.4),metal=1.,rough=.34)
BRASS=M('brass',color=(.72,.47,.19),metal=1.,rough=.24)
CRINK=M('crinkle',color=(.012,.0125,.0135),rough=.42,spec=.5).nrm('normals_0015.webp',3.2,.38)
RUB=M('rubber',color=(.014,.014,.015),rough=.55); GLOSS=M('gloss',color=(.012,.012,.013),rough=.12,coat=.6,coatr=.05)
IVORY=M('ivory',color=(.78,.72,.58),rough=.35); BLACKW=M('hand',color=(.02,.012,.008),rough=.3,coat=.7,coatr=.08)
# ---------------- desk
box('desk',(36,9,.5),WOOD,(4.35,.6,-.25),bev=.06)
FL=M('dark',color=(.01,.012,.014),rough=.9); add('floor',bm2(lambda b:bmesh.ops.create_grid(b,x_segments=1,y_segments=1,size=60)),FL,(0,0,-7.5)); box('wall',(80,.3,30),FL,(0,14,5),bev=0)
# ---------------- Turing print + essay
TX,EX,PG,DX,CX,MX,PX=-7.1,-3.95,3.75,7.7,10.1,12.5,15.8; DHR=1704/2060
P=M('photo',rough=.3,coat=.18,coatr=.2); P.tex(img(A+'tex/turing.png'))
turing=sheet('turing',1.5,1.987,P,lambda u,t:.012+.10*max(0,(u-.55))**2+.30*max(0,(1-t)-.72)*max(0,u-.6)+.02*(2*t-1)**2,(TX,.1,.0),(0,0,.085))
E=M('essay',rough=.72,spec=.3); etex=E.tex(img(A+'t2/essay.png')); ERING=[img(A+'t2/essay.png')]+[img(A+f't2/essay_r{k:02d}.jpg') for k in range(1,17)]; E.nrm('normals_0014.webp',.8,.35,'UV')
essay=sheet('essay',2.15,3.06,E,lambda u,t:.045+.012*math.sin(u*5+t*3)+.35*max(0,u-.8)*max(0,t-.8)*4+.016*math.sin(t*9),(EX,.25,0),(0,0,-.045))
DH=M('dh',rough=.32,coat=.3,coatr=.15); DH.tex(img(A+'t2/dhall.png'))
dh=sheet('dhall',2.3,2.3*DHR,DH,lambda u,t:.02+.12*max(0,u-.6)**2+.03*(2*t-1)**2,(DX,.6,0),(0,0,.06))
PGM=M('pg',rough=.72,spec=.3); pgtex=PGM.tex(img(A+'t2/page_u00.jpg')); PGM.nrm('normals_0014.webp',.8,.3,'UV'); PGI=[img(A+f't2/page_u{k:02d}.jpg') for k in range(11)]
pg=sheet('page',1.9,1.9*2240/1700,PGM,lambda u,t:.05+.01*math.sin(u*4+t*3)+.3*max(0,u-.8)*max(0,.25-t)*4+.014*math.sin(t*8),(PG,.3,0),(0,0,-.05))
MC=M('mc',rough=.3,coat=.18,coatr=.2); _j=img(A+'tex/mccarthy.png'); MC.tex(_j); mc=sheet('mc',1.75,1.75*_j.size[1]/_j.size[0],MC,lambda u,t:.02+.10*max(0,(u-.55))**2+.02*(2*t-1)**2,(MX,.35,0),(0,0,.07))
# ---------------- magnifier
def magnifier(loc,rz,R=.98):
    e=bpy.data.objects.new('mag',None); e.location=loc; e.rotation_euler=(0,0,rz); col.objects.link(e)
    GL=M('glass',color=(.985,1,.99),rough=0.,trans=1.,ior=1.52)
    def f(b):
        bmesh.ops.create_uvsphere(b,u_segments=96,v_segments=48,radius=1)
        for v in b.verts: v.co=(v.co.x*R,v.co.y*R,v.co.z*.115)
    lp=GL.n('ShaderNodeLightPath'); tr=GL.n('ShaderNodeBsdfTransparent'); mxs=GL.n('ShaderNodeMixShader'); o=next(n for n in GL.t.nodes if n.type=='OUTPUT_MATERIAL')
    GL.l(lp.outputs['Is Shadow Ray'],mxs.inputs[0]); GL.l(GL.b.outputs[0],mxs.inputs[1]); GL.l(tr.outputs[0],mxs.inputs[2]); GL.l(mxs.outputs[0],o.inputs[0])
    add('lens',bm2(f),GL,(0,0,.30),par=e)
    torus(R+.035,.062,BRASS,(0,0,.30),par=e,s1=96,s2=16)
    cyl('ferr',.07,.36,BRASS,(0,-R-.24,.29),(math.pi/2+.06,0,0),e); cyl('hand',.115,1.75,BLACKW,(0,-R-1.28,.21),(math.pi/2+.08,0,0),e,r2=.085); return e
mag=magnifier((EX+.02,.31,0),-.55)
# ---------------- desk lamp (real source of the warm light)
def lamp(x,y,aim=(0,-1.9),h=3.7):
    cyl('base',.72,.13,CRINK,(x,y,.065),bev=.04); cyl('post',.045,h,BRASS,(x,y,h/2))
    e=bpy.data.objects.new('hd',None); e.location=(x+aim[0]*.45,y+aim[1]*.45,h+.05); e.rotation_euler=(math.radians(-24) if aim[1]<0 else 0,0,0); col.objects.link(e)
    L=math.hypot(aim[0],aim[1])*.45; cyl('arm',.035,L,BRASS,(x+aim[0]*.225,y+aim[1]*.225,h),(math.pi/2,0,math.atan2(aim[0],-aim[1])))
    prof=[(.16,.62),(.2,.55),(.24,.5),(.5,.28),(.82,-.02),(.86,-.06)]; v=[];fa=[];n=64
    for r,z in prof:
        for i in range(n): a=2*math.pi*i/n; v.append((r*math.cos(a),r*math.sin(a),z))
    for j in range(len(prof)-1):
        for i in range(n): fa.append((j*n+i,j*n+(i+1)%n,(j+1)*n+(i+1)%n,(j+1)*n+i))
    me=bpy.data.meshes.new('sh'); me.from_pydata(v,[],fa); s=add('shade',me,M('shade',color=(.02,.085,.07),rough=.28,coat=.6),par=e); m=s.modifiers.new('s','SOLIDIFY'); m.thickness=.02
    B=M('bulb',color=(1,.8,.5),emis=0.,ecol=(1,.66,.32)); add('bulb',bm2(lambda b:bmesh.ops.create_uvsphere(b,u_segments=24,v_segments=16,radius=.17)),B,(0,0,.12),par=e).visible_glossy=False
    return B
BULB=lamp(-5.75,2.75)
# ---------------- phone
PH=M('screen',color=(0,0,0),rough=.12,coat=.25,coatr=.05,spec=.25); ptex=PH.tex(img(A+'tex/phone_00_0.png'),'Emission Color'); PH.set(emis=2.2)
ph=bpy.data.objects.new('ph',None); ph.location=(PX,.1,0); ph.rotation_euler=(0,0,.10); col.objects.link(ph)
def pbody(b):
    bmesh.ops.create_cube(b,size=1); bmesh.ops.scale(b,vec=(.80,1.66,.085),verts=b.verts)
    bmesh.ops.bevel(b,geom=[e for e in b.edges if abs((e.verts[0].co-e.verts[1].co).z)>.05],offset=.125,segments=12,affect='EDGES'); bmesh.ops.bevel(b,geom=[e for e in b.edges if e.calc_face_angle(0)>.9],offset=.022,segments=4,affect='EDGES')
add('body',bm2(pbody),M('ti',color=(.09,.092,.1),metal=1.,rough=.3),(0,0,.0445),par=ph)
def rr(w,h,r,n=12):
    p=[]
    for cx,cy,a0 in((w/2-r,h/2-r,0),(-w/2+r,h/2-r,90),(-w/2+r,-h/2+r,180),(w/2-r,-h/2+r,270)):
        for i in range(n+1): a=math.radians(a0+90*i/n); p.append((cx+r*math.cos(a),cy+r*math.sin(a),0))
    return p
def plate(w,h,r,mat,z,par):
    p=rr(w,h,r); me=bpy.data.meshes.new('pl'); me.from_pydata(p,[],[tuple(range(len(p)))]); L=me.uv_layers.new()
    for l in me.loops: q=p[l.vertex_index]; L.data[l.index].uv=(q[0]/w+.5,q[1]/h+.5)
    return add('pl',me,mat,(0,0,z),par=par,smooth=False)
plate(.775,1.632,.11,GLOSS,.0878,ph); plate(.742,1.566,.095,PH,.0885,ph)
IMG={}
for n in range(18):
    for c in(0,1): IMG[n,c]=img(A+f'tex/phone_{n:02d}_{c}.png')
SENT=img(A+'t2/phone_sent.png'); DOTS=[img(A+f't2/dots_{k:02d}.png') for k in range(24)]
exec(open(H+'typewriter.py').read())
# ---------------- light
W=bpy.data.worlds.new('w'); sc.world=W; W.use_nodes=True; nt=W.node_tree; bg=next(n for n in nt.nodes if n.type=='BACKGROUND'); et=nt.nodes.new('ShaderNodeTexEnvironment'); et.image=img(N+'hdri_apartment.exr'); nt.links.new(et.outputs[0],bg.inputs[0])
hs=nt.nodes.new('ShaderNodeHueSaturation'); hs.inputs['Saturation'].default_value=.35; mxx=nt.nodes.new('ShaderNodeMix'); mxx.data_type='RGBA'; mxx.blend_type='MULTIPLY'; mxx.inputs[0].default_value=1; mxx.inputs[7].default_value=(.42,.74,.86,1)
nt.links.new(et.outputs[0],hs.inputs['Color']); nt.links.new(hs.outputs[0],mxx.inputs[6]); nt.links.new(mxx.outputs[2],bg.inputs[0]); bg.inputs[1].default_value=.035
warm=(1,.74,.48); cool=(.36,.62,.72)
def LT(kind,e,size,loc,tgt,c,spot=None,gloss=False):
    l=light(kind,e,size,loc,tgt,c,spot,1.); o=col.objects[-1]; o.visible_glossy=gloss; return l,o
KEY=LT('SPOT',0,.42,(-5.75,1.75,4.0),(-5.4,.1,0),warm,118); SOFT=LT('AREA',0,1.5,(-8.6,3.4,3.6),(-6,.2,0),warm,gloss=True); FILL=LT('AREA',0,3.,(-9.5,-3.5,4.5),(-5.5,0,0),(.55,.8,.85),gloss=True)
TKEY=LT('SPOT',0,.35,(-2.6,-.6,6.2),(.1,.5,1.4),warm,62,True); TRIM=LT('AREA',0,2.4,(3.8,3.6,4.2),(0,.6,1.4),cool,gloss=True)
PKEY=LT('SPOT',0,.42,(PG-1.0,1.7,4.8),(PG+.5,.4,0),warm,74); DKEY=LT('SPOT',0,.42,(DX-.8,2.0,5.0),(DX+.9,.4,0),warm,80)
WINT=LT('AREA',0,2.6,(CX+1.2,3.8,3.8),(CX,.4,0),(.40,.70,1.),gloss=True); WTOP=LT('SPOT',0,.6,(CX-.6,.2,5.6),(CX,.4,0),(.50,.76,1.),70)
MKEY=LT('SPOT',0,.42,(MX+.6,1.7,4.5),(MX+.5,.3,0),warm,76); AMB=LT('AREA',0,2.2,(PX-3.6,4.6,2.2),(PX-.4,-.2,0),cool,gloss=True)
FPS=24; END=73.6; NF=int(END*FPS)
def ss(a,b,t): x=min(1,max(0,(t-a)/(b-a))); return x*x*x*(x*(6*x-15)+10)
def win(a,b,c,d,t): return ss(a,b,t)*(1-ss(c,d,t))
EV=dict(sent=2.72,lamp=4.75,turing=6.15,ring=11.7,ty2=16.6,cps2=11.5,ty3=21.1,cps3=10.,ring2=24.75,page=30.05,under=31.0,dhall=36.75,cold=41.2,roll=42.7,roll1=46.6,mc=51.25,phone=57.2)
ROWN=(19,33,26); ADV=49.109375; pxw=lambda px:(px/1700-.5)*2.55
CAM=[(-.6,(PX+.34,-1.30,1.42),(PX+.02,.13,.07)),(2.75,(PX+.08,-.90,1.15),(PX-.02,.13,.07)),
 (4.35,(5.0,-4.6,4.1),(3.0,.5,.5)),
 (6.0,(TX+1.06,-2.2,3.05),(TX+.74,.0,.05)),(9.3,(TX+.84,-2.0,2.88),(TX+.67,.04,.05)),
 (10.7,(EX+.02,-1.75,2.75),(EX,.24,.12)),(14.3,(EX+.10,-1.38,2.34),(EX+.02,.28,.14)),
 (16.0,(-1.55,-5.1,3.85),(-1.36,.6,2.02)),(19.3,(-1.29,-4.8,3.68),(-1.24,.6,2.02)),
 (21.0,(-.3,-2.3,2.88),(-.12,1.,1.95)),(23.6,(-.92,-2.2,2.82),(-.80,1.,1.97)),
 (25.7,(.72,-4.5,3.6),(.86,.9,1.98)),(28.2,(.92,-4.7,3.62),(1.0,.9,1.98)),
 (30.0,(PG+.12,-.85,2.55),(PG+.02,.86,.05)),(31.9,(PG+.10,-.72,2.45),(PG+.02,.88,.05)),
 (33.1,(PG+.86,-1.7,3.32),(PG+.80,.70,.05)),(35.0,(PG+.94,-1.58,3.22),(PG+.84,.70,.05)),
 (36.7,(DX+1.24,-3.45,4.45),(DX+1.19,.62,.05)),(40.6,(DX+1.40,-3.25,4.28),(DX+1.27,.62,.05)),
 (42.3,(CX+.18,-1.9,3.2),(CX+.02,.58,.05)),(49.6,(CX+.0,-1.5,2.86),(CX,.58,.05)),
 (51.2,(MX+.94,-2.25,3.36),(MX+.80,.3,.05)),(55.8,(MX+.80,-2.05,3.18),(MX+.74,.32,.05)),
 (57.4,(PX+.85,-1.9,2.75),(PX+.70,.12,.05)),(61.9,(PX+.76,-1.68,2.55),(PX+.66,.13,.05)),
 (66.2,(4.7,-23.0,17.9),(4.7,1.2,2.9)),(75,(4.7,-24.2,18.9),(4.7,1.2,2.9))]
tt=[c[0] for c in CAM]; cp=PchipInterpolator(tt,np.array([c[1] for c in CAM])); ct=PchipInterpolator(tt,np.array([c[2] for c in CAM]))
from scipy.ndimage import gaussian_filter1d
_t=np.arange(-.5,74.5,1/96); _p=gaussian_filter1d(cp(_t),27,axis=0,mode='nearest'); _q=gaussian_filter1d(ct(_t),23,axis=0,mode='nearest')
def cam(t):
    i=lambda a:np.array([np.interp(t,_t,a[:,k]) for k in range(3)]); w=1+4*ss(62,66,t)
    h=np.array([.012*math.sin(1.7*t)+.006*math.sin(4.1*t+1),.010*math.sin(1.3*t+2)+.005*math.sin(3.7*t),.008*math.sin(1.9*t+.5)])*w
    return Vector(i(_p)+h),Vector(i(_q)+h*.6)
def fst(t): return .95-.55*ss(2.7,3.8,t)+.25*ss(9.2,10.7,t)-.20*ss(14.4,16,t)+.15*ss(28.2,30,t)+.15*ss(35,36.6,t)+5.*ss(61.9,65.5,t)
co=bpy.data.cameras.new('c'); C=bpy.data.objects.new('c',co); col.objects.link(C); sc.camera=C; C.rotation_mode='QUATERNION'; co.lens=42; co.clip_end=200; co.dof.use_dof=True; co.dof.aperture_blades=8
def look(t):
    p,q=cam(t); C.location=p; C.rotation_quaternion=(q-p).to_track_quat('-Z','Y'); co.dof.focus_distance=(q-p).length; co.dof.aperture_fstop=fst(t)
PRN=[(turing,(TX,.1),.085,'turing',1),(pg,(PG,.3),-.05,'page',-1),(dh,(DX,.6),.06,'dhall',1),(mc,(MX,.35),.07,'mc',-1)]
def drop(t):
    for o,(x,y),rz,k,sg in PRN:
        t1=EV[k]; t0=t1-.78; u=min(1,max(0,(t-t0)/(t1-t0))); pgx=k=='page'; z=(1-u*u)*(1.05 if pgx else 2.6) if u<1 else 0; b=0 if t<t1 else .05*math.exp(-(t-t1)*9)*abs(math.sin((t-t1)*16))
        o.location=(x-(1.5 if pgx else .5)*sg*(1-u)**(1.2 if pgx else 2),y+(.5 if pgx else -.35)*(1-u),z+b); o.rotation_euler=(.55*(1-u),-.35*sg*(1-u),rz+.5*sg*(1-u)); o.hide_render=t<t0
def typed(t):
    """state of the machine: chars typed, carriage x, which texture v sits on the print line"""
    k2=int(min(33,max(0,(t-EV['ty2'])*EV['cps2']))); k3=int(min(26,max(0,(t-EV['ty3'])*EV['cps3'])))
    e2=EV['ty2']+33/EV['cps2']; e3=EV['ty3']+26/EV['cps3']
    X=lambda n,k:-pxw((1700-n*ADV)/2+k*ADV+ADV/2)
    sm=lambda n,k,t0,c:X(n,k-1+ss(0,1,min(1,((t-t0)*c-k)/.45)) if k>0 else 0)      # carriage steps after each strike
    if t<e2+.25: cx=sm(33,k2,EV['ty2'],EV['cps2'])
    elif t<EV['ty3']: cx=X(33,33)+(X(26,0)-X(33,33))*ss(e2+.3,e2+.95,t)
    elif t<e3+.3: cx=sm(26,k3,EV['ty3'],EV['cps3'])
    else: cx=X(26,26)*(1-ss(e3+.3,e3+.95,t))
    v=(1-460/1500)+((1-745/1500)-(1-460/1500))*ss(e2+.35,e2+.8,t); return k2,k3,cx,v
_cache={}
def pframe(v):
    k=round(v,4)
    if _cache.get('v')==k: return
    _cache['v']=k; f=wrap(k); nx,ny=24,120; a=[]
    for j in range(ny+1):
        for i in range(nx+1): a+=list(f(i/nx,j/ny,(i/nx-.5)*2.55,(j/ny-.5)*2.25))
    paper.data.vertices.foreach_set('co',a); paper.data.update()
def state(t):
    n=int(min(17,max(0,(t+.25)/.105)))
    if t<50: ptex.image=SENT if t>EV['sent'] else IMG[n,1 if (n<17 or int(t*2.2)%2==0) else 0]
    else: ptex.image=DOTS[int(t*24*.8)%24]
    PH.set(emis=2.6*(1-.8*ss(3.2,4.4,t))*(1-ss(7,8,t))+2.6*ss(EV['phone'],EV['phone']+.5,t)+.015)
    etex.image=ERING[int(round(16*ss(EV['ring'],EV['ring']+1.05,t)))]; pgtex.image=PGI[int(round(10*ss(EV['under'],EV['under']+.75,t)))]
    k2,k3,cx,v=typed(t); r2=int(round(14*ss(EV['ring2'],EV['ring2']+.95,t))); ptx.image=img(A+(f't2/typed_r{r2:02d}.jpg' if r2 else f't2/typed_{19+k2+k3-1:03d}.jpg')); CAR.location.x=cx; pframe(v)
    for ch,L in KEYS.items():
        for o,z in L: o.location.z=z
    for row,k,t0,c in((ROWS2,k2,EV['ty2'],EV['cps2']),(ROWS3,k3,EV['ty3'],EV['cps3'])):
        for j in(k-1,k-2):
            if 0<=j<len(row) and k<=len(row):
                d=(t-t0)*c-(j+1); 
                if 0<=d<1.6 and row[j] in KEYS:
                    for o,z in KEYS[row[j]]: o.location.z=z-.075*math.sin(math.pi*min(1,d/1.6))
    k=flick(t,EV['lamp']); w=1.9*ss(62.5,66.5,t); lamp=k*(1-.45*ss(14.5,16,t)-.35*ss(28.5,30,t)-.17*ss(40.8,42.5,t))+w*.6
    BULB.set(emis=26*min(1,lamp)); E=[(KEY,1500*lamp),(SOFT,38*lamp),(FILL,34*lamp),
      (TKEY,420*win(3.3,4.0,5,6,t)+950*win(14.6,16.2,28.6,30.2,t)+900*w),(TRIM,(170+260*(1-ss(4.4,5.2,t)))*win(2.8,3.5,14,15,t)+150*win(14.6,16.2,29,30.5,t)+110*w),
      (PKEY,1250*win(28.4,29.8,35.2,37,t)+1000*w),(DKEY,1500*win(35.0,36.4,40.9,42.6,t)+1000*w),
      (WINT,150*win(EV['cold'],43,50,51.4,t)+150*win(2.6,3.2,4.3,5.2,t)+40*w),(WTOP,900*win(EV['cold'],43,49.8,51.2,t)+350*w),
      (MKEY,1250*win(49.9,51.3,56.2,58,t)+1050*w),(AMB,95*(1-ss(4.0,5.2,t))+80*ss(56.5,58,t))]
    for (l,o),e in E: l.energy=e; o.hide_render=e<.01
    bg.inputs[1].default_value=.035+.03*w
ROWS2='DARTMOUTH SUMMER RESEARCH PROJECT'; ROWS3='ON ARTIFICIAL INTELLIGENCE'
def flick(t,t0):
    if t<t0: return 0
    d=t-t0; return (1 if d<.06 else .15) if d<.13 else ss(.13,.75,d)*.45+.55*ss(.13,.3,d)
sc.render.engine='CYCLES'; cy=sc.cycles; cy.device='CPU'; cy.use_denoising=True; cy.denoiser='OPENIMAGEDENOISE'; cy.denoising_quality='BALANCED'; cy.max_bounces=6; cy.diffuse_bounces=2; cy.glossy_bounces=3; cy.transmission_bounces=6; cy.caustics_reflective=False; cy.caustics_refractive=False; cy.use_adaptive_sampling=True; cy.adaptive_threshold=.03; cy.sample_clamp_indirect=4; cy.use_light_tree=False; W.cycles.sampling_method='NONE'
sc.view_settings.view_transform='AgX'; sc.view_settings.look='AgX - Medium High Contrast'; sc.render.use_persistent_data=True; sc.render.image_settings.file_format='PNG'; sc.render.fps=FPS
def res(w,h,s): sc.render.resolution_x=w; sc.render.resolution_y=h; cy.samples=s
def go(path): t=time.time(); sc.render.filepath=path; bpy.ops.render.render(write_still=True); print('done',path,round(time.time()-t,1),flush=True)
# text planes for post: centre, half-right vector, half-up vector
def desk(x,y,w,h,r=0.): return ((x,y,.004),(w/2*math.cos(r),w/2*math.sin(r),0),(-h/2*math.sin(r),h/2*math.cos(r),0))
def wallp(x,y,z,w,h): return ((x,y,z),(w/2,0,0),(0,h/2*.35,h/2*.94))
PL={'tur':desk(-5.70,.27,1.2,.768,.02),'typ':wallp(-2.70,.95,2.47,1.45,.928),'nam':wallp(2.62,.95,2.45,1.6,1.024),'pag':desk(5.55,.78,1.42,.909),'cnt':desk(CX,.95,2.2,.72),'dha':desk(CX,.14,2.2,.62),'mcc':desk(14.12,.42,1.34,.858),'pho':desk(17.16,.30,1.42,.909)}
