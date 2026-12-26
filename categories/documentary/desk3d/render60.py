"""60 fps render modes. Put this after your world code (it uses its sc, C, co, cam, look, drop, state, fst, EV, PL, NF, FPS=60, res, go) and set
   MOV = [the objects that move by themselves, at most 3; drop(t) must place them], V = working folder with keys.json.
   python your_world.py proj | key k n w h spp outdir [t0 t1] | geo k n [t0 t1]"""
import json,sys
m=sys.argv[1]
if m=='proj':
    from bpy_extras.object_utils import world_to_camera_view as wv
    sc.render.resolution_x,sc.render.resolution_y=1920,1080; O={k:[] for k in PL}; Mx=[]; Mo=[]; F=[]
    for f in range(NF):
        t=f/FPS; look(t); drop(t); bpy.context.view_layer.update()
        for k,(c,r,u) in PL.items():
            c,r,u=Vector(c),Vector(r),Vector(u); O[k].append([[*wv(sc,C,x)] for x in(c-r+u,c+r+u,c+r-u,c-r-u)])
        Mx.append([list(x) for x in C.matrix_world.inverted()][:3]); Mo.append([[list(x) for x in o.matrix_world][:3] for o in MOV]); F.append([co.dof.focus_distance,fst(t)])
    K=np.array(Mx); foc=42/36*1920; sp=[]
    for f in range(NF):      # how far a point under the picture moves in one frame, px
        g=min(f+1,NF-1); p,q=cam(f/FPS); P=np.array([list(q+Vector(d)) for d in((0,0,0),(.6,0,0),(-.6,0,0),(0,.4,0),(0,-.4,0))])*1.; r=[]
        for i in(f,g): c=P@K[i][:,:3].T+K[i][:,3]; r.append(np.stack([foc*c[:,0]/-c[:,2],foc*c[:,1]/-c[:,2]],1))
        sp.append(float(np.hypot(*(r[1]-r[0]).T).max()))
    json.dump(dict(planes=O,cam=Mx,mov=Mo,foc=F,speed=sp,ev=EV,nf=NF),open(V+'proj4.json','w')); print('ok',NF,'max px/frame',max(sp))
elif m=='key':      # k n w h spp out [t0 t1]: the good frames, 16 bit
    k,n,w,h,s=map(int,sys.argv[2:7]); O=V+sys.argv[7]+'/'; r=[float(x) for x in sys.argv[8:10]] or [0,1e9]; os.makedirs(O,exist_ok=True); sc.render.threads_mode='FIXED'; sc.render.threads=1; res(w,h,s); sc.render.image_settings.color_depth='16'; sc.render.image_settings.compression=15
    KF=[f for f in json.load(open(V+'keys.json')) if r[0]<=f/FPS<=r[1]]; KF=[f for q in(0,2,1,3) for f in KF[q::4]]
    for i,f in enumerate(KF):
        o=O+f'{f:05d}.png'
        if i%n!=k or os.path.exists(o): continue
        t=f/FPS; cy.seed=f; state(t); drop(t); look(t); tmp=V+f'out/tmp_{k}.png'; go(tmp); os.replace(tmp,o)
elif m=='geo':      # k n t0 t1: distance and object number for key frames (and every frame while something moves by itself)
    k,n=map(int,sys.argv[2:4]); r=[float(x) for x in sys.argv[4:6]] or [0,1e9]; O=V+'geo/'; os.makedirs(O,exist_ok=True); sc.render.threads_mode='FIXED'; sc.render.threads=1; res(960,540,1)
    cy.use_denoising=False; co.dof.use_dof=False; cy.max_bounces=0; cy.pixel_filter_type='BOX'; cy.filter_width=.01; cy.use_adaptive_sampling=False; vl=bpy.context.view_layer; vl.use_pass_z=True; vl.use_pass_object_index=True
    def ch(o,i):
        for c in o.children: c.pass_index=i; ch(c,i)
    for i_,o_ in enumerate(MOV): o_.pass_index=i_+1; ch(o_,i_+1)
    for l in[x for x in bpy.data.objects if x.type=='LIGHT']: l.hide_render=True
    bpy.data.objects['lens'].pass_index=4; GG=M('gg'); bpy.data.objects['lens'].data.materials.clear(); bpy.data.objects['lens'].data.materials.append(GG.m)
    bg.inputs[1].default_value=0; ims=sc.render.image_settings
    try: ims.media_type='MULTI_LAYER_IMAGE'
    except Exception: pass
    ims.file_format='OPEN_EXR_MULTILAYER'; ims.color_depth='32'; ims.exr_codec='ZIP'
    L=sorted(set(json.load(open(V+'keys.json')))); L=[f for f in L if r[0]<=f/FPS<=r[1]]
    import OpenEXR
    for i,f in enumerate(L):
        o=O+f'{f:05d}.npz'
        if i%n!=k or os.path.exists(o): continue
        t=f/FPS; look(t); drop(t); tmp=V+f'out/geo_{k}.exr'; sc.render.filepath=tmp; t0=time.time(); bpy.ops.render.render(write_still=True)
        X=OpenEXR.File(tmp,separate_channels=True); C_=X.parts[0].channels if len(X.parts)==1 else {n:c for p in X.parts for n,c in p.channels.items()}
        if i<n: print(list(C_)[:20],round(time.time()-t0,2),flush=True)
        z=next(c.pixels for n,c in C_.items() if 'Depth' in n); ix=next(c.pixels for n,c in C_.items() if 'Index' in n); np.savez_compressed(o,z=z.astype('f4'),i=np.rint(ix).astype('u1'))
