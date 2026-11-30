#!/usr/bin/env python3
"""Documentary demo v2: three.js night-sea reconstruction + 3D evidence board with a real-coastline map.
OUT env (default ./doc2), MAP env (baked map.json from tools/bake_map.mjs)."""
import os, math, json, random
HERE = os.environ.get("WORK", ".")
OUT = os.environ.get("OUT", os.path.join(HERE, "doc2"))
MAPJ = json.load(open(os.environ.get("MAP", os.path.join(HERE, "tools", "map.json"))))
W, H, DUR = 1920, 1080, 25.6
RED, CREAM, INK, TEAL = "#D0312D", "#EAE3D2", "#34261A", "#16282A"
FONTS = """@font-face{font-family:'DocSerif';font-weight:700;src:url('assets/fonts/Caladea-Bold.ttf') format('truetype')}
@font-face{font-family:'DocMono';font-weight:700;src:url('assets/fonts/FreeMonoBold.ttf') format('truetype')}
@font-face{font-family:'BnSerif';font-weight:800;src:url('assets/fonts/noto-serif-bengali-bengali-800-normal.woff2') format('woff2')}"""
random.seed(11)

# timeline of the film
A = (0.0, 4.6)      # 3D cold open
B = (4.4, 10.6)     # board: map + route
C = (10.4, 15.8)    # 3D: iceberg + impact
D = (15.6, 20.8)    # board: notes + lifeboats
E = (20.6, 25.6)    # 3D: sinking + thesis
IMPACT = 13.6
LIGHTS_OUT = 23.2

# ============================ 3D SHIP (three.js) ============================
ship_js = r"""
(function(){
const W=1920,H=1080;
const cv=document.getElementById('s3-cv');
const renderer=new THREE.WebGLRenderer({canvas:cv,antialias:true,preserveDrawingBuffer:true});
renderer.setPixelRatio(1); renderer.setSize(W,H,false);
renderer.outputEncoding=THREE.sRGBEncoding; renderer.toneMapping=THREE.ACESFilmicToneMapping; renderer.toneMappingExposure=0.95;
const scene=new THREE.Scene(); scene.background=new THREE.Color(0x070d12); scene.fog=new THREE.FogExp2(0x0a1419,0.0105);
const cam=new THREE.PerspectiveCamera(38,W/H,0.1,900);
// seeded random
let seed=12345; const rnd=()=>{seed=(seed*16807)%2147483647; return (seed-1)/2147483646;};
// lights
scene.add(new THREE.AmbientLight(0x2b3d4a,0.9));
const hemi=new THREE.HemisphereLight(0x6f8fa8,0x05080a,0.55); scene.add(hemi);
const moon=new THREE.DirectionalLight(0xbcd3e6,1.35); moon.position.set(40,38,-90); scene.add(moon);
// sky: stars + moon disc + glow
const sg=new THREE.BufferGeometry(); const sp=[];
for(let i=0;i<1400;i++){const a=rnd()*Math.PI*2, e=0.04+rnd()*1.2, r=600; sp.push(r*Math.cos(e)*Math.cos(a), r*Math.sin(e), r*Math.cos(e)*Math.sin(a));}
sg.setAttribute('position',new THREE.Float32BufferAttribute(sp,3));
scene.add(new THREE.Points(sg,new THREE.PointsMaterial({color:0xcfe2ff,size:1.6,sizeAttenuation:false,fog:false,transparent:true,opacity:.85})));
function glowTex(inner,outer){const c=document.createElement('canvas');c.width=c.height=256;const g=c.getContext('2d');const gr=g.createRadialGradient(128,128,0,128,128,128);gr.addColorStop(0,inner);gr.addColorStop(0.18,inner);gr.addColorStop(0.22,outer);gr.addColorStop(1,'rgba(0,0,0,0)');g.fillStyle=gr;g.fillRect(0,0,256,256);return new THREE.CanvasTexture(c);}
const moonS=new THREE.Sprite(new THREE.SpriteMaterial({map:glowTex('rgba(240,246,255,1)','rgba(150,185,215,.28)'),fog:false,transparent:true,depthWrite:false}));
moonS.position.set(170,130,-470); moonS.scale.set(110,110,1); scene.add(moonS);
// ocean
const og=new THREE.PlaneGeometry(700,700,180,180); og.rotateX(-Math.PI/2);
const opos=og.attributes.position; const obase=opos.array.slice();
const ocean=new THREE.Mesh(og,new THREE.MeshLambertMaterial({color:0x021017}));
scene.add(ocean);
// moon glitter strip on the water
const glit=new THREE.Mesh(new THREE.PlaneGeometry(26,420),new THREE.MeshBasicMaterial({map:glowTex('rgba(180,205,230,.55)','rgba(120,150,180,.12)'),transparent:true,depthWrite:false,blending:THREE.AdditiveBlending,opacity:.35}));
glit.visible=false;
// moon glitter: sparkles on the water toward the moon, each twinkling from its own seeded phase
const GN=2600, gpos=[], gph=[], gcol=new Float32Array(GN*3);
const md=new THREE.Vector2(170,-470).normalize();
for(let i=0;i<GN;i++){const along=70+Math.pow(rnd(),0.7)*380; const lat=(rnd()-0.5)*(4+along*0.16);
  gpos.push(md.x*along - md.y*lat, 0.12, md.y*along + md.x*lat); gph.push(rnd()*6.283, 2+rnd()*5);}
const gg=new THREE.BufferGeometry(); gg.setAttribute('position',new THREE.Float32BufferAttribute(gpos,3)); gg.setAttribute('color',new THREE.BufferAttribute(gcol,3));
const glitter=new THREE.Points(gg,new THREE.PointsMaterial({size:0.9,sizeAttenuation:true,map:glowTex('rgba(255,255,255,1)','rgba(255,255,255,.25)'),vertexColors:true,transparent:true,depthWrite:false,blending:THREE.AdditiveBlending,fog:false}));
scene.add(glitter);
function twinkle(t){for(let i=0;i<GN;i++){const v=Math.pow(Math.max(0,Math.sin(gph[i*2]+t*gph[i*2+1])),6)*1.4; gcol[i*3]=v*0.8; gcol[i*3+1]=v*0.88; gcol[i*3+2]=v; } gg.attributes.color.needsUpdate=true;}
function waves(t){
  for(let i=0;i<opos.count;i++){const x=obase[i*3], z=obase[i*3+2];
    opos.array[i*3+1]=0.22*Math.sin(x*0.08+t*0.9)+0.16*Math.sin(z*0.11-t*1.1+x*0.03)+0.07*Math.sin((x+z)*0.31+t*1.7)+0.04*Math.sin(x*0.63-z*0.4+t*2.3);}
  opos.needsUpdate=true; og.computeVertexNormals();
}
// ---------- ship ----------
const ship=new THREE.Group(); scene.add(ship);
const shape=new THREE.Shape(); shape.moveTo(-13.0,-1.42); shape.lineTo(8.5,-1.42); shape.quadraticCurveTo(12.6,-1.25,13.8,0); shape.quadraticCurveTo(12.6,1.25,8.5,1.42); shape.lineTo(-13.0,1.42); shape.quadraticCurveTo(-14.3,0,-13.0,-1.42);
function hull(depth,y,color,rough){const g=new THREE.ExtrudeGeometry(shape,{depth:depth,bevelEnabled:false,curveSegments:16}); g.rotateX(-Math.PI/2); const m=new THREE.Mesh(g,new THREE.MeshStandardMaterial({color:color,roughness:rough,metalness:0.15})); m.position.y=y; ship.add(m); return m;}
hull(1.0,-1.0,0x5a1410,0.7);         // anti-fouling red below waterline
hull(2.45,0.0,0x0d0e10,0.45);        // black hull
const band=hull(0.06,2.25,0xd9d2c0,0.6); band.scale.set(1.004,1,1.004);
const white=new THREE.MeshStandardMaterial({color:0xe7e1d3,roughness:0.55});
function box(l,h,w,x,y,z,mat){const m=new THREE.Mesh(new THREE.BoxGeometry(l,h,w),mat||white); m.position.set(x,y,z); ship.add(m); return m;}
box(22.5,0.06,2.78,-1.0,2.47,0,new THREE.MeshStandardMaterial({color:0x8a6a45,roughness:0.8})); // deck
box(18.6,0.85,2.5,-0.6,2.9,0); box(15.0,0.7,2.2,-0.2,3.67,0); box(2.2,0.6,2.4,8.6,3.6,0); box(13.6,0.08,2.36,-0.2,4.05,0,new THREE.MeshStandardMaterial({color:0x6d5a44}));
// funnels
const buff=new THREE.MeshStandardMaterial({color:0xc69a52,roughness:0.6}), blk=new THREE.MeshStandardMaterial({color:0x0b0b0c,roughness:0.5});
[6.0,2.7,-0.6,-3.9].forEach(fx=>{const g=new THREE.Group(); const c=new THREE.Mesh(new THREE.CylinderGeometry(0.58,0.62,3.0,28),buff); c.position.y=1.5; g.add(c);
  const tp=new THREE.Mesh(new THREE.CylinderGeometry(0.585,0.585,0.6,28),blk); tp.position.y=2.75; g.add(tp); g.position.set(fx,4.05,0); g.rotation.z=0.11; g.scale.z=0.82; ship.add(g);});
[[11.2,7.5],[-10.6,6.8]].forEach(([mx,mh])=>{const m=new THREE.Mesh(new THREE.CylinderGeometry(0.06,0.09,mh,8),blk); m.position.set(mx,2.5+mh/2,0); m.rotation.z=0.06; ship.add(m);});
// rigging lines
const lm=new THREE.LineBasicMaterial({color:0x222428}); const lg=new THREE.BufferGeometry().setFromPoints([new THREE.Vector3(13.6,2.6,0),new THREE.Vector3(11.65,10.0,0),new THREE.Vector3(-10.2,9.3,0),new THREE.Vector3(-13.4,2.6,0)]); ship.add(new THREE.Line(lg,lm));
// portholes + windows (emissive, switched off for the blackout)
const lightMat=new THREE.MeshBasicMaterial({color:0xffcf78,toneMapped:false});
const pg=new THREE.PlaneGeometry(0.11,0.11); const pts=[];
function rowAt(y,z0,x0,x1,step,skip){for(let x=x0;x<=x1;x+=step){ if(rnd()<skip) continue; pts.push([x,y,z0]); pts.push([x,y,-z0]);}}
rowAt(0.85,1.425,-12.2,8.2,0.34,0.25); rowAt(1.45,1.425,-12.2,8.4,0.34,0.2); rowAt(2.0,1.425,-11.8,8.6,0.34,0.3);
rowAt(2.85,1.255,-9.4,8.4,0.42,0.15); rowAt(3.6,1.105,-7.0,6.8,0.48,0.25);
const inst=new THREE.InstancedMesh(pg,lightMat,pts.length); const dm=new THREE.Object3D();
pts.forEach((p,i)=>{dm.position.set(p[0],p[1],p[2]+(p[2]>0?0.004:-0.004)); dm.rotation.set(0,p[2]>0?0:Math.PI,0); dm.updateMatrix(); inst.setMatrixAt(i,dm.matrix);}); ship.add(inst);
const halo=new THREE.Sprite(new THREE.SpriteMaterial({map:glowTex('rgba(255,200,120,.35)','rgba(255,170,90,.08)'),transparent:true,depthWrite:false,blending:THREE.AdditiveBlending}));
halo.scale.set(34,9,1); halo.position.set(-1,2.2,1.6); ship.add(halo);
// reflection of the lights on the water
const refl=new THREE.Mesh(new THREE.PlaneGeometry(26,5),new THREE.MeshBasicMaterial({map:glowTex('rgba(255,190,110,.5)','rgba(255,160,80,.1)'),transparent:true,depthWrite:false,blending:THREE.AdditiveBlending,opacity:.45}));
refl.rotation.x=-Math.PI/2; refl.position.set(-1,0.08,3.6); ship.add(refl);
// wake foam
const wake=new THREE.Mesh(new THREE.PlaneGeometry(30,3.2),new THREE.MeshBasicMaterial({map:glowTex('rgba(220,235,240,.45)','rgba(200,220,230,.1)'),transparent:true,depthWrite:false,opacity:.5}));
wake.rotation.x=-Math.PI/2; wake.position.set(-24,0.07,0); ship.add(wake);
// ---------- iceberg ----------
function hash(x,y,z){const s=Math.sin(x*127.1+y*311.7+z*74.7)*43758.5453; return s-Math.floor(s);}
function vnoise(x,y,z){const xi=Math.floor(x),yi=Math.floor(y),zi=Math.floor(z),xf=x-xi,yf=y-yi,zf=z-zi; const f=t=>t*t*(3-2*t);
  let r=0; for(let a=0;a<2;a++)for(let b=0;b<2;b++)for(let c=0;c<2;c++){const w=(a?f(xf):1-f(xf))*(b?f(yf):1-f(yf))*(c?f(zf):1-f(zf)); r+=w*hash(xi+a,yi+b,zi+c);} return r;}
const ig=new THREE.IcosahedronGeometry(1,5); const ip=ig.attributes.position;
for(let i=0;i<ip.count;i++){let x=ip.getX(i),y=ip.getY(i),z=ip.getZ(i); const n=vnoise(x*2.2+3,y*2.2,z*2.2)*0.55+vnoise(x*5,y*5,z*5)*0.22;
  const up=Math.max(0,y); const peak=1+up*(0.9+1.4*vnoise(x*1.3,0,z*1.3)); const k=0.75+n; ip.setXYZ(i,x*k,y*k*peak,z*k);}
ig.computeVertexNormals();
const berg=new THREE.Mesh(ig,new THREE.MeshStandardMaterial({color:0x8fa7b5,roughness:0.92,metalness:0.0,flatShading:true,emissive:0x030a10}));
berg.scale.set(3.4,3.3,2.8); berg.position.set(9.2,0.2,5.0); scene.add(berg);
const chunks=[]; for(let i=0;i<9;i++){const m=new THREE.Mesh(new THREE.IcosahedronGeometry(0.18+rnd()*0.2,0),berg.material); m.userData={vx:-1-rnd()*2,vy:1.5+rnd()*2,vz:-1.0-rnd()*1.4,sx:6.5+rnd()*1.2,sy:3.2+rnd()*1.5,sz:3.4+rnd()*0.6}; m.visible=false; scene.add(m); chunks.push(m);}
// ---------- shots ----------
const lerp=(a,b,u)=>a+(b-a)*u, cl=(u)=>Math.min(1,Math.max(0,u)), ease=(u)=>u<.5?2*u*u:1-Math.pow(-2*u+2,2)/2;
const IMPACT=__IMPACT__, LOUT=__LOUT__;
function renderAt(t){
  waves(t); twinkle(t); berg.visible=false; chunks.forEach(c=>c.visible=false);
  let lights=1; ship.rotation.set(0,0,0); ship.position.set(0,0,0); halo.material.opacity=1; refl.material.opacity=.45;
  const hx=Math.sin(t*0.7)*0.06, hy=Math.sin(t*0.53+1)*0.05;   // handheld drift
  if(t<__CSTART__){                                    // A: broadside cruise under the moon
    const u=t/4.6; const sx=-4+1.9*t; ship.position.x=sx; ship.position.y=0.05*Math.sin(t*0.8);
    ship.rotation.x=0.012*Math.sin(t*0.6);
    cam.position.set(sx+lerp(-7,2,ease(u)),lerp(2.0,2.8,u),lerp(30,24,ease(u))); cam.lookAt(sx+lerp(4,1,u)+hx,2.6+hy,0);
    cam.fov=38;
  } else if(t<__ESTART__){                             // C: the iceberg, hard-a-port, impact
    const v=t-__CSTART__; berg.visible=true; const vi=IMPACT-__CSTART__;
    const vel=v<vi?2.4:2.4*Math.max(0.25,1-(v-vi)*0.35);
    const sx=-14.2+(v<vi?2.4*v:2.4*vi+ (2.4*(v-vi) - 0.42*(v-vi)*(v-vi))); ship.position.x=Math.min(sx,-6.9);
    ship.rotation.y=-0.2*ease(cl((v-(vi-1.7))/1.9));               // turning away (bow to port)
    ship.position.z=-0.9*ease(cl((v-(vi-1.2))/2.0));
    let sh=0; if(v>vi&&v<vi+0.7){sh=(1-(v-vi)/0.7)*0.35;}
    cam.position.set(lerp(31,27,ease(cl(v/5))) + Math.sin(t*61)*sh,lerp(7.5,6,cl(v/5))+Math.sin(t*47)*sh,lerp(-20,-16,cl(v/5)));
    cam.lookAt(lerp(6,4,cl(v/5))+hx,2.4+hy,1.5); cam.fov=40;
    if(v>vi){ chunks.forEach(c=>{const d=c.userData,tt=v-vi; c.visible=true; c.position.set(d.sx+d.vx*tt,Math.max(-0.2,d.sy+d.vy*tt-4.9*tt*tt),d.sz+d.vz*tt); c.rotation.set(tt*3,tt*2,0);}); ship.rotation.x=0.025*cl((v-vi)/1.5);}
    if(v>vi&&v<vi+0.08) lights=0.4;
  } else {                                             // E: going down
    const w=t-__ESTART__; ship.position.x=0; const k=ease(cl(w/5));
    ship.rotation.z=-0.04-0.16*k; ship.position.y=-0.5-2.2*k; ship.position.z=-2;
    ship.rotation.x=0.04;
    cam.position.set(lerp(-6,-3,k),lerp(4.5,3.6,k),lerp(42,34,k)); cam.lookAt(2+hx,0.8+hy,0); cam.fov=36;
    const lo=LOUT-__ESTART__;
    if(w>lo-0.6&&w<lo){ const f=Math.floor((w-(lo-0.6))*14)%3; lights=f===1?0.15:1; }
    if(w>=lo) lights=0;
  }
  lightMat.color.setRGB(1.0*lights+0.02,0.81*lights+0.02,0.47*lights+0.02); halo.material.opacity=lights; refl.material.opacity=.45*lights;
  wake.material.opacity=t<__ESTART__?0.5:0.0;
  cam.updateProjectionMatrix(); renderer.render(scene,cam);
}
window.addEventListener('hf-seek',e=>renderAt(e.detail.time));
renderAt(0);
})();
"""
ship_js = (ship_js.replace("__IMPACT__", str(IMPACT)).replace("__LOUT__", str(LIGHTS_OUT))
           .replace("__CSTART__", str(C[0] + 0.2)).replace("__ESTART__", str(E[0] + 0.2)))

ship_comp = f'''<template>
<style>{FONTS}
#root{{position:absolute;inset:0;background:#05090c;overflow:hidden}}
#s3-cv{{position:absolute;inset:0;width:{W}px;height:{H}px}}
.lbl3{{position:absolute;left:64px;bottom:58px;font-family:DocMono;font-weight:700;font-size:28px;letter-spacing:6px;color:#C9D6DA;opacity:.75}}
.tag3{{position:absolute;background:#0E0E0E;color:#F1ECE0;font-family:DocMono;font-weight:700;font-size:40px;letter-spacing:5px;padding:12px 26px;box-shadow:0 10px 22px rgba(0,0,0,.6)}}
#yr3{{position:absolute;left:0;right:0;top:300px;text-align:center;font-family:DocSerif;font-weight:700;font-size:170px;color:{CREAM};letter-spacing:8px;text-shadow:0 8px 40px rgba(0,0,0,.6)}}
#yr3 small{{display:block;font-family:DocMono;font-size:36px;letter-spacing:14px;color:{RED};margin-top:4px}}
#th{{position:absolute;left:0;right:0;top:250px;padding:50px 0 60px;text-align:center;background:linear-gradient(180deg,transparent,rgba(0,0,0,.55) 25%,rgba(0,0,0,.55) 75%,transparent)}}
#th1{{font-family:DocMono;font-weight:700;font-size:84px;color:{CREAM};letter-spacing:6px;position:relative;display:inline-block;opacity:0}}
#th1 i{{position:absolute;left:-12px;right:-12px;top:50%;height:10px;background:{RED};transform-origin:0 50%;display:block}}
#th2{{font-family:BnSerif;font-weight:800;font-size:96px;color:#F4EEDF;margin-top:40px;opacity:0;text-shadow:0 6px 30px rgba(0,0,0,.7)}}
#th2 b{{color:{RED}}}
#imp{{position:absolute;inset:0;background:#EAF4FF;opacity:0}}
</style>
<div id="root" data-composition-id="ship3d" data-width="{W}" data-height="{H}" data-layout-allow-overlap>
<canvas id="s3-cv" width="{W}" height="{H}"></canvas>
<div id="imp"></div>
<div id="lb3" class="lbl3" data-layout-ignore>3D RECONSTRUCTION · NOT FOOTAGE</div>
<div class="tag3" id="tg3" style="left:120px;top:690px">RMS TITANIC</div>
<div class="tag3" id="tg4" style="left:120px;top:790px;font-size:32px;background:{RED}">NORTH ATLANTIC · 14 APR 1912 · 11:40 PM</div>
<div id="yr3">1912<small>THE MAIDEN VOYAGE</small></div>
<div id="th"><div id="th1">“UNSINKABLE”<i id="th1s"></i></div><div id="th2">মাত্র ২ ঘণ্টা ৪০ মিনিটে ডুবে গেল<b>।</b></div></div>
</div>
<script>{ship_js}</script>
<script>(function(){{
const tl=gsap.timeline({{paused:true}});
function typeOn(sel,t,n){{ tl.fromTo(sel,{{clipPath:'inset(0 100% 0 0)'}},{{clipPath:'inset(0 0% 0 0)',duration:n/22,ease:'steps('+n+')'}},t); }}
tl.set(['#tg3','#tg4','#yr3'],{{opacity:0}},0);
tl.set('#tg3',{{opacity:1}},0.9); typeOn('#tg3',0.9,11); tl.to('#tg3',{{opacity:0,duration:0.3}},4.0);
tl.fromTo('#yr3',{{opacity:0,y:30,scale:1.25}},{{opacity:1,y:0,scale:1,duration:1.1,ease:'power3.out'}},1.9);
tl.to('#yr3',{{opacity:0,duration:0.4}},3.9);
tl.set('#tg4',{{opacity:1}},{C[0] + 0.9}); typeOn('#tg4',{C[0] + 0.9},37); tl.to('#tg4',{{opacity:0,duration:0.3}},{IMPACT - 0.4});
tl.fromTo('#imp',{{opacity:0}},{{opacity:0.75,duration:0.04}},{IMPACT}); tl.to('#imp',{{opacity:0,duration:0.35}},{IMPACT + 0.05});
tl.fromTo('#th1',{{opacity:0,y:16}},{{opacity:1,y:0,duration:0.4,ease:'power2.out'}},{LIGHTS_OUT + 0.3});
tl.fromTo('#th1s',{{scaleX:0}},{{scaleX:1,duration:0.3,ease:'power2.in'}},{LIGHTS_OUT + 0.85});
tl.fromTo('#th2',{{opacity:0,y:20}},{{opacity:1,y:0,duration:0.5,ease:'power2.out'}},{LIGHTS_OUT + 1.1});
tl.set('#lb3',{{opacity:0}},{LIGHTS_OUT + 0.2});
tl.set('#root',{{opacity:1}},{DUR - 0.01});
window.__timelines['ship3d']=tl;
}})();</script>
</template>'''

# ============================ shared board helpers ============================
def torn(w, h, top=True, bottom=False, seed=1, amp=10):
    r = random.Random(seed); pts = []
    n = 46
    if top:
        for i in range(n + 1):
            pts.append((i / n * 100, (r.random() * amp) / h * 100))
    else:
        pts += [(0, 0), (100, 0)]
    if bottom:
        for i in range(n, -1, -1):
            pts.append((i / n * 100, 100 - (r.random() * amp) / h * 100))
    else:
        pts += [(100, 100), (0, 100)]
    return "polygon(" + ",".join(f"{x:.2f}% {y:.2f}%" for x, y in pts) + ")"


BOARD_CSS = f"""{FONTS}
#root{{position:absolute;inset:0;overflow:hidden;background:#091112;perspective:1700px}}
.stage{{position:absolute;inset:0;transform-style:preserve-3d}}
.world{{position:absolute;left:0;top:0;width:4000px;height:2600px;transform-origin:0 0;background:url('assets/img/board.jpg') center/cover}}
.cw{{position:absolute;transform-style:preserve-3d}}
.sh{{position:absolute;inset:0;background:rgba(0,0,0,.78);filter:blur(22px);border-radius:8px}}
.card{{position:absolute;inset:0}}
.paper{{background:url('assets/img/paper.jpg') center/cover}}
.tag{{background:#0E0E0E;color:#F1ECE0;font-family:DocMono;font-weight:700;font-size:36px;letter-spacing:4px;padding:10px 22px;white-space:nowrap;box-shadow:0 8px 16px rgba(0,0,0,.5)}}
.tagw{{position:absolute}}
.vig{{position:absolute;inset:0;background:radial-gradient(ellipse at center, transparent 50%, rgba(0,0,0,.7) 100%);pointer-events:none}}
"""


def card(cid, cx, cy, w, h, rot, inner, cls="card", clip=""):
    st = f"clip-path:{clip};" if clip else ""
    return (f'<div class="cw" id="{cid}" style="left:{cx - w / 2}px;top:{cy - h / 2}px;width:{w}px;height:{h}px">'
            f'<div class="sh" id="{cid}-sh"></div><div class="{cls}" id="{cid}-c" style="{st}">{inner}</div></div>')


def fly_in(cid, t, rot, frm, d=0.9):
    """card drops in from above the board in 3D: lifted shadow, then lands"""
    x0, y0, rx, ry, rz = frm
    return (f"tl.fromTo('#{cid}',{{x:{x0},y:{y0},z:700,rotationX:{rx},rotationY:{ry},rotation:{rz},opacity:0}},"
            f"{{x:0,y:0,z:0,rotationX:0,rotationY:0,rotation:{rot},opacity:1,duration:{d},ease:'power3.out'}},{t});"
            f"tl.fromTo('#{cid}-sh',{{x:60,y:90,scale:1.12,opacity:0.15}},{{x:8,y:16,scale:1,opacity:1,duration:{d},ease:'power3.out'}},{t});"
            f"tl.fromTo('#{cid}-c',{{filter:'blur(6px)'}},{{filter:'blur(0px)',duration:{d * 0.6},ease:'power2.out'}},{t});")


def cam_js(world, keys):
    out = []
    for (t, d, cx, cy, z, r, e) in keys:
        v = f"{{x:{960 - cx * z},y:{540 - cy * z},scale:{z},rotation:{r}"
        out.append(f"tl.set('{world}',{v}}},{t});" if d == 0 else f"tl.to('{world}',{v},duration:{d},ease:'{e}'}},{t});")
    return "\n".join(out)


def comp(cid, css, html, js):
    return f'''<template>
<style>{css}</style>
<div id="root" data-composition-id="{cid}" data-width="{W}" data-height="{H}" data-layout-allow-overflow data-layout-allow-overlap>
{html}
</div>
<script>(function(){{
const tl=gsap.timeline({{paused:true}});
function draw(sel,t,d,e){{ document.querySelectorAll(sel).forEach(p=>{{p.setAttribute('pathLength','100');p.style.strokeDasharray='100 120';tl.fromTo(p,{{strokeDashoffset:110}},{{strokeDashoffset:0,duration:d,ease:e||'power1.inOut'}},t);}}); }}
function typeOn(sel,t,n){{ tl.fromTo(sel,{{clipPath:'inset(0 100% 0 0)'}},{{clipPath:'inset(0 0% 0 0)',duration:n/22,ease:'steps('+n+')'}},t); }}
function pop(sel,t){{ tl.fromTo(sel,{{scale:0,opacity:0,transformOrigin:'50% 50%'}},{{scale:1,opacity:1,duration:0.28,ease:'back.out(3)'}},t); }}
{js}
window.__timelines['{cid}']=tl;
}})();</script>
</template>'''


# ============================ BOARD 1: the voyage map ============================
mw, mh = MAPJ["W"], MAPJ["H"]
MAPC = (2000, 1250)              # card centre in world
ROT_MAP = 1.2
countries = sorted(MAPJ["countries"], key=lambda c: -c["cx"])   # east -> west, Europe first
csvg = "".join(f'<path class="cty" id="ct{i}" d="{c["d"]}" style="transform-origin:{c["cx"]}px {c["cy"]}px"/>' for i, c in enumerate(countries))
P = MAPJ["pts"]
pin_svg = ""
for i, k in enumerate(["SOUTHAMPTON", "CHERBOURG", "QUEENSTOWN", "NEW YORK"]):
    x, y = P[k]
    dx, dy, anc = {"SOUTHAMPTON": (16, -14, "start"), "CHERBOURG": (16, 34, "start"), "QUEENSTOWN": (-16, -14, "end"), "NEW YORK": (-16, 30, "end")}[k]
    pin_svg += (f'<g id="mp{i}" style="transform-origin:{x}px {y}px"><circle cx="{x}" cy="{y}" r="9" fill="{RED}" stroke="#111" stroke-width="3"/>'
                f'<text x="{x + dx}" y="{y + dy}" text-anchor="{anc}" font-family="DocMono" font-weight="700" font-size="26" fill="{CREAM}" stroke="#0b1a1a" stroke-width="5" paint-order="stroke">{k}</text></g>')
sx, sy = P["SINK"]
map_inner = f'''<svg viewBox="0 0 {mw} {mh}" width="{mw}" height="{mh}" style="position:absolute;inset:0">
<defs><radialGradient id="seaG" cx="45%" cy="45%" r="75%"><stop offset="0" stop-color="#284B48"/><stop offset="1" stop-color="#15302F"/></radialGradient>
<filter id="landShade"><feDropShadow dx="0" dy="3" stdDeviation="2" flood-color="#000" flood-opacity=".45"/></filter></defs>
<rect width="{mw}" height="{mh}" fill="url(#seaG)"/>
<path d="{MAPJ["graticule"]}" fill="none" stroke="#5E8580" stroke-opacity=".28" stroke-width="1.5"/>
<g filter="url(#landShade)">{csvg}</g>
<text x="{mw * 0.62}" y="{mh * 0.93}" text-anchor="middle" font-family="DocSerif" font-weight="700" font-size="58" fill="#7FA29C" fill-opacity=".55" letter-spacing="16">NORTH ATLANTIC</text>
<path id="m-plan" d="{MAPJ["plan"]}" fill="none" stroke="{CREAM}" stroke-opacity=".55" stroke-width="5" stroke-dasharray="3 13" stroke-linecap="round" opacity="0"/>
<path id="m-route" d="{MAPJ["route"]}" fill="none" stroke="{RED}" stroke-width="7" stroke-linecap="round" stroke-linejoin="round"/>
{pin_svg}
<g id="m-ship"><circle r="20" fill="{RED}" opacity=".25"/><circle r="9" fill="#fff" stroke="{RED}" stroke-width="5"/></g>
<path id="m-ring" d="M{sx - 62} {sy + 4} C{sx - 64} {sy - 50}, {sx + 66} {sy - 48}, {sx + 62} {sy + 6} C{sx + 58} {sy + 52}, {sx - 56} {sy + 50}, {sx - 66} {sy - 6}" fill="none" stroke="{RED}" stroke-width="7" stroke-linecap="round"/>
<g id="m-x" opacity="0"><path d="M{sx - 14} {sy - 14} L{sx + 14} {sy + 14} M{sx + 14} {sy - 14} L{sx - 14} {sy + 14}" stroke="{RED}" stroke-width="7" stroke-linecap="round"/></g>
<text x="24" y="{mh - 22}" font-family="DocMono" font-weight="700" font-size="20" fill="#9FC0BA" data-layout-ignore>COASTLINES: NATURAL EARTH · ROUTE APPROXIMATE</text>
</svg>
'''
board1_css = BOARD_CSS + f"""
.cty{{fill:#5A7E70;stroke:#132625;stroke-width:1.2;opacity:0}}
.datec{{position:absolute;right:40px;top:34px;width:330px;height:78px;background:#0E0E0E;box-shadow:0 8px 16px rgba(0,0,0,.5)}}
.dt{{position:absolute;inset:0;display:flex;align-items:center;justify-content:center;font-family:DocMono;font-weight:700;font-size:38px;letter-spacing:3px;color:#F1ECE0;opacity:0}}
.datec2{{position:absolute;right:90px;top:60px;width:340px;height:80px;background:#0E0E0E;box-shadow:0 8px 16px rgba(0,0,0,.5)}}
.mapframe{{position:absolute;inset:0;border:14px solid #E6DECB;box-shadow:inset 0 0 0 3px #2A1E14}}
"""
board1_html = f'''<div class="stage" id="b1-stage"><div class="world" id="b1-world">
{card("mc", MAPC[0], MAPC[1], mw + 28, mh + 28, ROT_MAP, f'<div style="position:absolute;left:14px;top:14px;width:{mw}px;height:{mh}px;overflow:hidden">{map_inner}</div><div class="mapframe"></div>', "card")}
<div class="tagw" style="left:{MAPC[0] - mw / 2 + sx + 70}px;top:{MAPC[1] - mh / 2 + sy + 70}px;transform:rotate(-2deg)"><div class="tag" id="b1-tg">THE LAST POSITION</div></div>
</div></div><div class="vig"></div>
<div class="datec2">{''.join(f'<span class="dt" id="dt{i}">{d} APR 1912</span>' for i, d in enumerate([10, 11, 12, 13, 14]))}</div>'''

# route marker keyframes and date steps
samp = MAPJ["samples"]
route_t0, route_t1 = 1.6, 4.0       # local to board1
kf = ",".join(f"{{x:{p[0]},y:{p[1]},duration:{(route_t1 - route_t0) / (len(samp) - 1):.4f}}}" for p in samp[1:])
b1_keys = [(0, 0, 2000, 1200, 0.98, -1.5, ""), (0.0, 1.1, 2000, 1250, 1.12, 0.0, "power3.out"),
           (1.4, 2.8, 1950, 1280, 1.22, 0.6, "sine.inOut"), (4.2, 1.2, MAPC[0] - mw / 2 + sx + 40, MAPC[1] - mh / 2 + sy + 20, 1.9, 1.5, "power2.inOut"),
           (5.55, 0.7, MAPC[0] - mw / 2 + sx, MAPC[1] - mh / 2 + sy, 9.0, 4, "power3.in")]
b1_js = [cam_js('#b1-world', b1_keys),
         "tl.fromTo('#b1-stage',{rotationY:-28,rotationX:8,x:700,filter:'blur(10px)'},{rotationY:0,rotationX:0,x:0,filter:'blur(0px)',duration:1.0,ease:'power3.out'},0);",
         fly_in("mc", 0.05, ROT_MAP, (180, -260, 38, -14, -8), 1.0)]
for i, c in enumerate(countries):
    t = 0.5 + i * (1.1 / len(countries))
    b1_js.append(f"tl.fromTo('#ct{i}',{{opacity:0,scale:0.55}},{{opacity:1,scale:1,duration:0.32,ease:'back.out(2.2)'}},{t:.3f});")
b1_js += [f"pop('#mp0',{route_t0 - 0.25});", f"pop('#mp1',{route_t0 + 0.2});", f"pop('#mp2',{route_t0 + 0.55});",
          f"tl.set('#m-ship',{{x:{samp[0][0]},y:{samp[0][1]}}},0); tl.fromTo('#m-ship',{{opacity:0}},{{opacity:1,duration:0.2}},{route_t0});",
          f"tl.to('#m-ship',{{keyframes:[{kf}]}},{route_t0});",
          f"draw('#m-route',{route_t0},{route_t1 - route_t0},'none');",
          f"tl.to('#m-plan',{{opacity:1,duration:0.4}},{route_t1 - 0.2}); pop('#mp3',{route_t1});",
          f"tl.set('#m-ring',{{opacity:0}},0); tl.set('#m-ring',{{opacity:1}},{route_t1 + 0.05}); draw('#m-ring',{route_t1 + 0.05},0.45,'power2.out');",
          f"pop('#m-x',{route_t1 + 0.3}); typeOn('#b1-tg',{route_t1 + 0.4},17);"]
for i in range(5):
    t = route_t0 + i * (route_t1 - route_t0) / 5
    b1_js.append(f"tl.set('#dt{i}',{{opacity:1}},{t:.2f});" + (f"tl.set('#dt{i}',{{opacity:0}},{t + (route_t1 - route_t0) / 5:.2f});" if i < 4 else ""))
b1_js.append(f"tl.to('#b1-stage',{{opacity:0,duration:0.35}},{B[1] - B[0] - 0.4});")
board1 = comp("board1", board1_css, board1_html, "\n".join(b1_js))

# ============================ BOARD 2: the night in numbers ============================
NOTES = (1250, 1300, 980, 600, -2.5)
COUNT = (2380, 1330, 820, 520, 3)
notes_inner = f'''<div class="nt">
<div class="nl h">CASE NOTES — RMS TITANIC</div>
<div class="nl">14 APR &nbsp;<span class="mk">11:40 PM<i id="n-ul" class="ul"></i></span> HITS ICEBERG</div>
<div class="nl">15 APR &nbsp;<span class="mk">2:20 AM<svg class="circ" viewBox="0 0 100 40" preserveAspectRatio="none"><path id="n-circ" d="M56 3 C82 3, 98 12, 97 21 C96 34, 70 39, 48 38 C22 37, 3 30, 4 19 C5 8, 26 3, 62 5" fill="none" stroke="{RED}" stroke-width="3.4" stroke-linecap="round"/></svg></span> SINKS</div>
<div class="nl sm">TIME AFLOAT AFTER IMPACT: <b id="n-tm">2 H 40 MIN</b></div></div>'''
count_steps = 22
cnt_a = "".join(f'<span class="cn" id="ca{i}">{round(1178 * (1 - (1 - i / (count_steps - 1)) ** 3)):,}</span>' for i in range(count_steps))
cnt_b = "".join(f'<span class="cn" id="cb{i}">~{round(2224 * (1 - (1 - i / (count_steps - 1)) ** 3)):,}</span>' for i in range(count_steps))
count_inner = f'''<div class="cc"><div class="row"><div class="lbl">LIFEBOAT SEATS</div><div class="num"><span class="ph">1,178</span>{cnt_a}</div></div>
<div class="bar"><i id="bar-a"></i></div>
<div class="row"><div class="lbl">PEOPLE ON BOARD</div><div class="num"><span class="ph">~2,224</span>{cnt_b}</div></div>
<div class="bar"><i id="bar-b" class="b"></i></div>
<div id="stamp" class="stamp">NOT ENOUGH</div></div>'''
board2_css = BOARD_CSS + f"""
.nt{{position:absolute;inset:0;padding:70px 66px}}
.nl{{font-family:DocMono;font-weight:700;font-size:42px;color:{INK};line-height:2.0;white-space:nowrap}}
.nl.h{{font-size:36px;letter-spacing:3px;border-bottom:3px solid {INK};margin-bottom:16px}}
.nl.sm{{font-size:32px;margin-top:10px}}
.nl b{{color:{RED}}}
.mk{{position:relative;display:inline-block}}
.ul{{position:absolute;left:-4px;right:-4px;bottom:8px;height:8px;background:{RED};border-radius:4px;transform-origin:0 50%;display:block}}
.circ{{position:absolute;left:-24px;top:-8px;width:calc(100% + 48px);height:calc(100% + 16px);overflow:visible}}
.cc{{position:absolute;inset:0;padding:44px 54px;background:#141616 linear-gradient(160deg,#1b1e1e,#0f1111);border:3px solid #2A2E2E}}
.row{{display:flex;justify-content:space-between;align-items:baseline;margin:8px 0 4px}}
.lbl{{font-family:DocMono;font-weight:700;font-size:30px;color:#B8C2BF;letter-spacing:2px}}
.num{{font-family:DocSerif;font-weight:700;font-size:96px;color:{CREAM};position:relative;text-align:right}}
.cn{{position:absolute;right:0;bottom:0;opacity:0}} .ph{{visibility:hidden}}
.bar{{height:16px;background:#2A2F2F;margin:2px 0 22px;position:relative}}
.bar i{{position:absolute;left:0;top:0;bottom:0;background:{CREAM};display:block;transform-origin:0 50%}}
.bar i.b{{background:{RED}}}
.stamp{{position:absolute;left:210px;top:372px;padding:8px 30px;border:9px solid {RED};color:{RED};font-family:DocMono;font-weight:700;font-size:66px;letter-spacing:6px;opacity:0;transform-origin:50% 50%;mix-blend-mode:screen}}
"""
board2_html = f'''<div class="stage" id="b2-stage"><div class="world" id="b2-world">
{card("nc", NOTES[0], NOTES[1], NOTES[2], NOTES[3], NOTES[4], notes_inner, "card paper", torn(NOTES[2], NOTES[3], True, False, 3, 16))}
{card("cc", COUNT[0], COUNT[1], COUNT[2], COUNT[3], COUNT[4], count_inner, "card")}
<svg style="position:absolute;left:0;top:0;width:4000px;height:2600px;overflow:visible;pointer-events:none" viewBox="0 0 4000 2600">
<path id="b2-str" d="M{NOTES[0] + 300} {NOTES[1] - 290} Q{(NOTES[0] + COUNT[0]) / 2 + 150} {NOTES[1] - 120} {COUNT[0] - 200} {COUNT[1] - 250}" fill="none" stroke="{RED}" stroke-width="5" stroke-linecap="round"/>
<circle id="b2-p1" cx="{NOTES[0] + 300}" cy="{NOTES[1] - 290}" r="13" fill="{RED}" stroke="#111" stroke-width="3"/>
<circle id="b2-p2" cx="{COUNT[0] - 200}" cy="{COUNT[1] - 250}" r="13" fill="{RED}" stroke="#111" stroke-width="3"/></svg>
</div></div><div class="vig"></div>'''
b2_keys = [(0, 0, 1250, 1300, 1.1, 1.0, ""), (0.0, 2.2, 1260, 1310, 1.32, -0.4, "sine.inOut"),
           (2.2, 0.8, 2380, 1330, 1.38, 0.5, "power3.inOut"), (3.0, 1.6, 2380, 1335, 1.48, 0.9, "sine.inOut")]
b2_js = [cam_js('#b2-world', b2_keys),
         "tl.fromTo('#b2-stage',{rotationY:24,x:-600,filter:'blur(10px)'},{rotationY:0,x:0,filter:'blur(0px)',duration:0.9,ease:'power3.out'},0);",
         fly_in("nc", 0.1, NOTES[4], (-200, -300, 42, 18, 10), 0.95),
         "tl.fromTo('#n-ul',{scaleX:0},{scaleX:1,duration:0.35,ease:'power2.out'},1.05);",
         "tl.set('#n-circ',{opacity:0},0); tl.set('#n-circ',{opacity:1},1.55); draw('#n-circ',1.55,0.45,'power2.out');",
         "tl.fromTo('#n-tm',{opacity:0},{opacity:1,duration:0.2},1.95);",
         fly_in("cc", 2.15, COUNT[4], (300, -200, 36, -22, -12), 0.85),
         "pop('#b2-p1',2.3); pop('#b2-p2',2.75); draw('#b2-str',2.35,0.6,'power2.inOut');",
         "tl.fromTo('#bar-a',{scaleX:0},{scaleX:0.53,duration:1.0,ease:'power2.out'},2.75);",
         "tl.fromTo('#bar-b',{scaleX:0},{scaleX:1,duration:1.0,ease:'power2.out'},3.1);",
         "tl.fromTo('#stamp',{opacity:0,scale:2.6,rotation:-16},{opacity:1,scale:1,rotation:-9,duration:0.16,ease:'power4.in'},3.85);",
         "tl.fromTo('#b2-stage',{x:-10},{x:10,duration:0.035,yoyo:true,repeat:7,ease:'none'},4.01); tl.set('#b2-stage',{x:0},4.3);",
         f"tl.to('#b2-stage',{{opacity:0,duration:0.35}},{D[1] - D[0] - 0.4});"]
for i in range(count_steps):
    t = 2.75 + i * 0.045
    b2_js.append(f"tl.set('#ca{i}',{{opacity:1}},{t:.3f});" + (f"tl.set('#ca{i}',{{opacity:0}},{t + 0.045:.3f});" if i < count_steps - 1 else ""))
    t2 = 3.1 + i * 0.045
    b2_js.append(f"tl.set('#cb{i}',{{opacity:1}},{t2:.3f});" + (f"tl.set('#cb{i}',{{opacity:0}},{t2 + 0.045:.3f});" if i < count_steps - 1 else ""))
board2 = comp("board2", board2_css, board2_html, "\n".join(b2_js))

# ============================ film grain overlay ============================
grain_js = "\n".join(f"tl.set('#gt',{{attr:{{seed:{k % 9 + 1}}}}},{k / 12:.3f});" for k in range(int(DUR * 12)))
grain = f'''<template>
<style>#root{{position:absolute;inset:0;pointer-events:none}} svg{{position:absolute;inset:0;opacity:.09;mix-blend-mode:overlay}}
#wm{{position:absolute;left:52px;top:44px;width:96px;height:36px;background:url('assets/img/logo_jr_alpha.png') center/contain no-repeat;opacity:.55}}</style>
<div id="root" data-composition-id="grain" data-width="{W}" data-height="{H}">
<svg viewBox="0 0 {W} {H}" width="{W}" height="{H}" preserveAspectRatio="none"><filter id="gf"><feTurbulence id="gt" type="fractalNoise" baseFrequency=".85" numOctaves="2" seed="1"/><feColorMatrix values="0 0 0 0 1  0 0 0 0 1  0 0 0 0 1  0 0 0 .55 0"/></filter><rect width="{W}" height="{H}" filter="url(#gf)"/></svg>
<div id="wm"></div></div>
<script>(function(){{const tl=gsap.timeline({{paused:true}});
{grain_js}
window.__timelines['grain']=tl;}})();</script>
</template>'''

os.makedirs(f"{OUT}/compositions", exist_ok=True)
for n, s in [("ship3d", ship_comp), ("board1", board1), ("board2", board2), ("grain", grain)]:
    open(f"{OUT}/compositions/{n}.html", "w").write(s)


def host(cid, st, du, z):
    return f'<div id="{cid}" data-composition-id="{cid}" data-composition-src="compositions/{cid}.html" data-start="{st}" data-duration="{du}" data-track-index="{z}" data-track-kind="graphics" data-width="{W}" data-height="{H}" style="z-index:{z}"></div>'


index = f'''<!doctype html>
<html lang="bn"><head><meta charset="UTF-8"/><meta name="viewport" content="width={W}, height={H}"/>
<script src="assets/lib/gsap.min.js"></script>
<script src="assets/lib/three.min.js"></script>
<style>*{{margin:0;padding:0;box-sizing:border-box}} html,body{{width:{W}px;height:{H}px;overflow:hidden;background:#000}} #root{{width:100%;height:100%;position:relative}}
#fade{{position:absolute;inset:0;background:#000;z-index:40}}</style>
</head><body>
<div id="root" data-composition-id="main" data-start="0" data-duration="{DUR}" data-width="{W}" data-height="{H}">
{host("ship3d", 0, DUR, 1)}
{host("board1", B[0], round(B[1] - B[0], 2), 3)}
{host("board2", D[0], round(D[1] - D[0], 2), 4)}
{host("grain", 0, DUR, 6)}
<div id="fade" class="clip" data-start="0" data-duration="{DUR}" data-track-index="7"></div>
<audio id="bed" class="clip" src="assets/sfx/bed.wav" data-start="0" data-duration="{DUR}" data-track-index="10" data-volume="1"></audio>
</div>
<script>
const tl=gsap.timeline({{paused:true}});
tl.fromTo('#fade',{{opacity:1}},{{opacity:0,duration:0.8}},0);
tl.to('#fade',{{opacity:1,duration:0.25}},{C[0] - 0.05}).to('#fade',{{opacity:0,duration:0.5}},{C[0] + 0.25});
tl.to('#fade',{{opacity:1,duration:0.25}},{E[0] - 0.05}).to('#fade',{{opacity:0,duration:0.6}},{E[0] + 0.25});
tl.to('#fade',{{opacity:1,duration:0.6,ease:'power1.in'}},{DUR - 0.6});
window.__timelines=window.__timelines||{{}}; window.__timelines["main"]=tl;
</script>
</body></html>'''
open(f"{OUT}/index.html", "w").write(index)
cues = {"duration": DUR, "whoosh": [B[0], B[0] + 5.5, D[0], C[0] + 0.1, E[0] + 0.1], "type": [[0.9, 11], [C[0] + 0.9, 37], [B[0] + 4.4, 17]],
        "thud": [1.9, IMPACT, D[0] + 3.85, LIGHTS_OUT], "engine": [[0.0, 4.4], [C[0], IMPACT]], "tension": [IMPACT, LIGHTS_OUT]}
json.dump(cues, open(f"{OUT}/cues.json", "w"))
print("ok", len(countries), "countries")
