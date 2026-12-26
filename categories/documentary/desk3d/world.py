"""Photoreal night desk for Blender (bpy): lamp, photo prints, printed page, magnifier, typewriter, phone, one camera path.
1 unit = 10 cm. render.py runs this file; see README.md. Change CAM, state() and drop() for a new story."""
import bpy,bmesh,math,sys,os,time,random
from mathutils import Vector,Quaternion,Euler,Matrix
import numpy as np
from scipy.interpolate import PchipInterpolator,CubicSpline
H=os.path.dirname(os.path.abspath(__file__))+'/'; A=os.path.abspath(os.environ.get('WORK','.'))+'/'; N=A+'maps/'   # WORK holds tex/, fonts/, maps/ (see README.md)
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
box('desk',(40,9,.5),WOOD,(0,.6,-.25),bev=.06)
FL=M('dark',color=(.01,.012,.014),rough=.9); add('floor',bm2(lambda b:bmesh.ops.create_grid(b,x_segments=1,y_segments=1,size=60)),FL,(0,0,-7.5)); box('wall',(80,.3,30),FL,(0,14,5),bev=0)
# ---------------- Turing print + essay
TX,EX,PX=-7.1,-3.95,8.6; _i=bpy.data.images.load(A+'tex/dhall.png'); DHR=_i.size[1]/_i.size[0]
P=M('photo',rough=.3,coat=.18,coatr=.2); P.tex(img(A+'tex/turing.png'))
turing=sheet('turing',1.5,1.987,P,lambda u,t:.012+.10*max(0,(u-.55))**2+.30*max(0,(1-t)-.72)*max(0,u-.6)+.02*(2*t-1)**2,(TX,.1,.0),(0,0,.085))
E=M('essay',rough=.72,spec=.3); etex=E.tex(img(A+'tex/essay.png')); ERING=[img(A+'tex/essay.png')]+[img(A+f'tex/essay_r{k:02d}.jpg') for k in range(1,17)]; E.nrm('normals_0014.webp',.8,.35,'UV')
essay=sheet('essay',2.15,3.06,E,lambda u,t:.045+.012*math.sin(u*5+t*3)+.35*max(0,u-.8)*max(0,t-.8)*4+.016*math.sin(t*9),(EX,.25,0),(0,0,-.045))
DH=M('dh',rough=.32,coat=.3,coatr=.15); DH.tex(img(A+'tex/dhall.png'))
dh=sheet('dhall',2.3,2.3*DHR,DH,lambda u,t:.02+.12*max(0,u-.6)**2+.03*(2*t-1)**2,(4.6,.75,0),(0,0,-.13))
MC=M('mc',rough=.3,coat=.18,coatr=.2); _j=img(A+'tex/mccarthy.png'); MC.tex(_j); mc=sheet('mc',1.75,1.75*_j.size[1]/_j.size[0],MC,lambda u,t:.02+.10*max(0,(u-.55))**2+.02*(2*t-1)**2,(6.75,.45,0),(0,0,.07)); mc.hide_render=True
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
exec(open(H+'typewriter.py').read())
# ---------------- light
W=bpy.data.worlds.new('w'); sc.world=W; W.use_nodes=True; nt=W.node_tree; bg=next(n for n in nt.nodes if n.type=='BACKGROUND'); et=nt.nodes.new('ShaderNodeTexEnvironment'); et.image=img(N+'hdri_apartment.exr'); nt.links.new(et.outputs[0],bg.inputs[0])
hs=nt.nodes.new('ShaderNodeHueSaturation'); hs.inputs['Saturation'].default_value=.35; mxx=nt.nodes.new('ShaderNodeMix'); mxx.data_type='RGBA'; mxx.blend_type='MULTIPLY'; mxx.inputs[0].default_value=1; mxx.inputs[7].default_value=(.42,.74,.86,1)
nt.links.new(et.outputs[0],hs.inputs['Color']); nt.links.new(hs.outputs[0],mxx.inputs[6]); nt.links.new(mxx.outputs[2],bg.inputs[0]); bg.inputs[1].default_value=.035
warm=(1,.74,.48); cool=(.36,.62,.72)
KEY=light('SPOT',0,.42,(-5.75,1.75,4.0),(-5.6,.1,0),warm,118,.9)
KEYO=col.objects[-1]; KEYO.visible_glossy=False; SOFT=light('AREA',0,1.5,(-8.6,3.4,3.6),(-6,.2,0),warm)
FILL=light('AREA',0,3.,(-9.5,-3.5,4.5),(-5.5,0,0),(.55,.8,.85))
TKEY=light('SPOT',0,.35,(-2.6,-.6,6.2),(.1,.5,1.4),warm,58,1.); TRIM=light('AREA',0,2.4,(3.8,3.6,4.2),(0,.6,1.4),cool)
AMB=light('AREA',26,2.2,(5.0,4.6,2.2),(8.2,-.2,0),cool)
# ---------------- time
FPS=24
def ss(a,b,t): x=min(1,max(0,(t-a)/(b-a))); return x*x*x*(x*(6*x-15)+10)
def flick(t,t0):   # filament catching
    if t<t0: return 0
    d=t-t0; return min(1,.55*(d>0)+.0)*(1 if d<.06 else .15 if d<.13 else 0)+(ss(.13,.75,d) if d>.13 else 0)
# (t, cam xyz, target xyz, fstop-ish blur)
CAM=[(-.6,(PX+.30,-1.30,1.40),(PX+.0,.13,.07)),
 (0,(PX+.27,-1.22,1.34),(PX+.0,.13,.07)),(2.45,(PX+.08,-.86,1.12),(PX-.02,.13,.07)),
 (3.55,(1.9,-3.7,3.3),(.1,.55,.95)),
 (5.0,(TX+1.15,-2.05,2.85),(TX+.80,.0,.05)),(7.05,(TX+.92,-1.85,2.72),(TX+.74,.04,.05)),
 (8.5,(EX+.02,-1.75,2.75),(EX+.0,.26,.12)),(11.,(EX+.10,-1.35,2.32),(EX+.02,.30,.14))]
tt=[c[0] for c in CAM]; cp=PchipInterpolator(tt,np.array([c[1] for c in CAM])); ct=PchipInterpolator(tt,np.array([c[2] for c in CAM]))
from scipy.ndimage import gaussian_filter1d
_t=np.arange(-.5,11.5,1/96); _p=gaussian_filter1d(cp(np.clip(_t,-.6,11.)),26,axis=0,mode='nearest'); _q=gaussian_filter1d(ct(np.clip(_t,-.6,11.)),22,axis=0,mode='nearest')
def cam(t):
    i=lambda a:np.array([np.interp(t,_t,a[:,k]) for k in range(3)])
    h=np.array([.012*math.sin(1.7*t)+.006*math.sin(4.1*t+1),.010*math.sin(1.3*t+2)+.005*math.sin(3.7*t),.008*math.sin(1.9*t+.5)])
    return Vector(i(_p)+h),Vector(i(_q)+h*.6)
co=bpy.data.cameras.new('c'); C=bpy.data.objects.new('c',co); col.objects.link(C); sc.camera=C; C.rotation_mode='QUATERNION'; co.lens=42; co.dof.use_dof=True; co.dof.aperture_fstop=.36; co.dof.aperture_blades=8
def fst(t): return .95-.55*ss(2.5,3.6,t)+.25*ss(7.2,8.6,t)
def place(p,q,focus=None,fstop=None):
    C.location=p; C.rotation_quaternion=(q-p).to_track_quat('-Z','Y'); co.dof.focus_distance=(q-p).length if focus is None else focus
    if fstop: co.dof.aperture_fstop=fstop
def drop(t):    # Turing print lands at 5.55 s
    t0,t1=4.05,4.8; x=min(1,max(0,(t-t0)/(t1-t0))); z=(1-x*x)*2.6 if x<1 else 0; b=0 if t<t1 else .05*math.exp(-(t-t1)*9)*abs(math.sin((t-t1)*16))
    turing.location=(TX-.5*(1-x)**2,.1-.35*(1-x),z+b); turing.rotation_euler=(.55*(1-x),-.35*(1-x),.085+.5*(1-x))
def state(t):
    n=int(min(17,max(0,(t+.25)/.105))); PHI=IMG[n,1 if (n<17 or int(t*2.2)%2==0) else 0]; ptex.image=PHI
    PH.set(emis=2.6*(1-.75*ss(2.9,4.2,t))+.02)
    etex.image=ERING[int(round(16*ss(8.75,9.75,t)))]
    k=flick(t,3.15); KEY.energy=1500*k; SOFT.energy=38*k; BULB.set(emis=26*k); FILL.energy=34*k; TKEY.energy=380*ss(2.5,3.2,t)*(1-ss(4.4,5.4,t)*.6); TRIM.energy=190; AMB.energy=95*(1-.8*ss(2.6,4,t))
sc.render.engine='CYCLES'; cy=sc.cycles; cy.device='CPU'; cy.use_denoising=True; cy.denoiser='OPENIMAGEDENOISE'; cy.max_bounces=6; cy.diffuse_bounces=2; cy.glossy_bounces=3; cy.transmission_bounces=6; cy.caustics_reflective=False; cy.caustics_refractive=False; cy.use_adaptive_sampling=True; cy.adaptive_threshold=.03; cy.sample_clamp_indirect=4
sc.view_settings.view_transform='AgX'; sc.view_settings.look='AgX - Medium High Contrast'; sc.view_settings.exposure=.0
sc.render.use_persistent_data=True; sc.render.image_settings.file_format='PNG'; sc.render.fps=FPS
def res(w,h,s): sc.render.resolution_x=w; sc.render.resolution_y=h; cy.samples=s
def go(path): t=time.time(); sc.render.filepath=path; bpy.ops.render.render(write_still=True); print('done',path,round(time.time()-t,1),flush=True)
