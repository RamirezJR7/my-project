"""Render the desk world (world.py) with Cycles.
  WORK=<dir> python3 render.py proj                                   # camera data for post.py (proj2.json); run after every camera change
  WORK=<dir> python3 render.py still 640 360 6 7.5 13.5 27            # stills by time in seconds -> sf/
  WORK=<dir> python3 render.py path <k> <n> 4                         # 320x180 look at every 4th frame -> q2/
  WORK=<dir> python3 render.py film <k> <n>                           # 1280x720 frames with motion blur -> fr2/
path/film: start n processes, k = 0..n-1 (one CPU thread each). Frames that exist are skipped, so a stopped render resumes."""
import sys,os,json; exec(open(os.path.dirname(os.path.abspath(__file__))+'/world.py').read())
m,a=sys.argv[1],sys.argv[2:]; [os.makedirs(A+d,exist_ok=True) for d in('out','sf','q2','fr2')]
if m=='proj':
    import json; from bpy_extras.object_utils import world_to_camera_view as wv
    sc.render.resolution_x,sc.render.resolution_y=1600,900; O={k:[] for k in PL}; M=[]; sp=[]; prev=None
    for f in range(NF):
        t=f/FPS; look(t); bpy.context.view_layer.update(); 
        for k,(c,r,u) in PL.items():
            c,r,u=Vector(c),Vector(r),Vector(u); O[k].append([[*wv(sc,C,x)] for x in(c-r+u,c+r+u,c+r-u,c-r-u)])
        M.append([list(x) for x in C.matrix_world.inverted()]+[[co.dof.focus_distance,fst(t)]])
        q=cam(t)[1]; P=[q+Vector(d) for d in((0,0,0),(.6,0,0),(-.6,0,0),(0,.4,0),(0,-.4,0))]; now=[wv(sc,C,x) for x in P]
        if prev: sp.append(max(math.hypot((a.x-b.x)*1600,(a.y-b.y)*900) for a,b in zip([wv(sc,C,x) for x in prev[1]],prev[0])))
        prev=(now,P)
    sp.append(sp[-1]); json.dump(dict(planes=O,cam=M,speed=sp,ev=EV,nf=NF),open(A+'proj2.json','w')); print('ok',NF)
elif m=='still':
    res(*map(int,a[:3]))
    for x in a[3:]: f=int(float(x)*FPS); t=f/FPS; state(t); drop(t); look(t); go(A+f'sf/{f:04d}.png')
elif m=='path':
    k,n,st=map(int,a); sc.render.threads_mode='FIXED'; sc.render.threads=1; res(320,180,2)
    for i,f in enumerate(range(0,NF,st)):
        if i%n==k: t=f/FPS; state(t); drop(t); look(t); go(A+f'q2/{f:04d}.png')
elif m=='film':
    k,n=map(int,a); sc.render.threads_mode='FIXED'; sc.render.threads=1; res(1280,720,8); sc.render.motion_blur_shutter=.5
    SP=json.load(open(A+'proj2.json'))['speed']; e2=EV['ty2']+33/EV['cps2']; e3=EV['ty3']+26/EV['cps3']
    WINS=[(EV[x]-.8,EV[x]+.05) for x in('turing','page','dhall','mc')]+[(e2+.25,e2+1.),(e3+.25,e3+1.)]
    def fast(f): t=f/FPS; return max(SP[max(0,f-1):f+2])>2.2 or any(a<=t<=b for a,b in WINS)      # where blur can be seen
    obs=[C]+[p[0] for p in PRN]+[CAR]
    def keys(f):      # the camera and everything that moves, one frame either side, so the shutter sees the motion
        for o in obs: o.animation_data_clear()
        for g in(f-1,f+1,f):
            t=g/FPS; look(t); drop(t); CAR.location.x=typed(t)[2]
            for o in obs:
                o.keyframe_insert('location',frame=g)
                if o is not CAR: o.keyframe_insert('rotation_quaternion' if o is C else 'rotation_euler',frame=g)
    order=[f for s0 in(0,2,1,3) for f in range(s0,NF,4)]      # every 4th frame first, so a problem shows early
    SKIP=set(json.load(open(A+'skip.json'))) if os.path.exists(A+'skip.json') else set()      # still holds: made later by fill.py
    for i,f in enumerate(order):
        if i%n!=k or f in SKIP or os.path.exists(A+f'fr2/{f:04d}.png'): continue
        t=f/FPS; b=fast(f); sc.render.use_motion_blur=b; cy.seed=f; state(t)
        if b: keys(f); sc.frame_set(f)
        else: [o.animation_data_clear() for o in obs]; look(t); CAR.location.x=typed(t)[2]; drop(t)
        for o,_,_,kk,_ in PRN: o.hide_render=t<EV[kk]-.78
        tmp=A+f'out/tmp_{k}.png'; go(tmp); os.replace(tmp,A+f'fr2/{f:04d}.png')
