#!/usr/bin/env python3
"""JR Stickman Motivation demo. Procedural frame-by-frame animation; silent MP4."""
import math, os, subprocess, sys
from functools import lru_cache
from PIL import Image, ImageDraw, ImageFont
import numpy as np

W,H,FPS,DUR=720,1280,10,60
OUT=sys.argv[1] if len(sys.argv)>1 else "jr-stickman-demo.mp4"
FONT="/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
FONT_B="/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
small=ImageFont.truetype(FONT_B,25)
lines=[
"I BROKE DOWN AFTER SEEING MY RESULT.","EVERYONE MOVED AHEAD. I WAS LEFT BEHIND.",
"I THOUGHT I COULD NEVER DO IT.","THAT NIGHT, I CLOSED ALL MY BOOKS.",
"BUT ONE NOTEBOOK WAS STILL OPEN.","I PROMISED TO STUDY ONE PAGE EVERY DAY.",
"ON THE FIRST DAY, I UNDERSTOOD NOTHING.","ON THE SECOND, I MADE MISTAKES AGAIN.",
"STILL, I FINISHED ONE PAGE EVERY DAY.","DAYS TURNED INTO WEEKS. WEEKS INTO MONTHS.",
"THE SUBJECT I FEARED STARTED TO MAKE SENSE.","ON EXAM DAY, MY HANDS DID NOT SHAKE.",
"WHEN RESULTS CAME, I WAS NOT THE SAME PERSON.","I DID NOT COME FIRST. BUT I DID NOT GIVE UP.",
"SOMETIMES, WINNING MEANS BEATING YOUR OLD LIMITS."]
@lru_cache(maxsize=15)
def bg(scene):
    warm=scene in (4,5,6,7,8,9)
    top=np.array((83,91,108) if not warm else (120,91,68),float)
    bot=np.array((10,22,42) if not warm else (46,35,28),float)
    yy=np.linspace(0,1,H)[:,None,None]
    arr=np.repeat((top[None,None,:]*(1-yy)+bot[None,None,:]*yy),W,axis=1).astype("uint8")
    im=Image.fromarray(arr,"RGB"); d=ImageDraw.Draw(im,"RGBA")
    d.rectangle((0,850,W,H),fill=(12,19,31,110) if not warm else (35,28,23,100))
    for i in range(8):
        x=i*105-25; ht=180+(i*73%220)
        d.rectangle((x,850-ht,x+72,850),fill=(12,22,37,125) if not warm else (54,42,31,110))
        for wy in range(875-ht,830,54):
            for wx in range(x+12,x+62,24): d.rectangle((wx,wy,wx+7,wy+12),fill=(228,194,125,65))
    if scene in range(3,10):
        d.rectangle((70,500,650,1010),fill=(63,48,37,180),outline=(180,142,93,90),width=4)
        d.rectangle((100,820,620,850),fill=(100,70,47,230))
        d.line((125,850,125,1080),fill=(48,35,28,255),width=18)
        d.line((595,850,595,1080),fill=(48,35,28,255),width=18)
        d.ellipse((500,180,550,230),fill=(255,215,130,180))
        d.line((525,230,525,340),fill=(190,145,83,150),width=5)
    if scene in (11,12):
        d.rectangle((80,250,640,960),fill=(18,28,44,180),outline=(130,155,185,120),width=6)
        for x in range(100,650,110): d.line((x,260,x,950),fill=(120,145,175,100),width=3)
    return im

def stick(d,x,y,pose,phase):
    s=1; head=46
    d.ellipse((x-head,y-head,x+head,y+head),fill=(246,246,242),outline=(13,17,24),width=5)
    hip=(x,y+head+180)
    d.line((x,y+head-2,hip[0],hip[1]),fill=(8,14,25),width=34)
    d.line((x,y+head-2,hip[0],hip[1]),fill=(34,48,70),width=25)
    if pose in ("sad","sit"):
        arms=[((x-8,y+110),(x-65,y+175),(x-90,y+245)),((x+8,y+110),(x+68,y+165),(x+80,y+225))]
    elif pose in ("write","study"):
        arms=[((x-8,y+110),(x-55,y+180),(x-20,y+255)),((x+8,y+110),(x+70,y+190),(x+20,y+255))]
    elif pose in ("stand","happy","exam"):
        arms=[((x-8,y+110),(x-75,y+65),(x-100,y+5)),((x+8,y+110),(x+75,y+65),(x+100,y+5))]
    else:
        swing=math.sin(phase*math.pi*2)*32
        arms=[((x-8,y+110),(x-75,y+160+swing),(x-95,y+230+swing)),((x+8,y+110),(x+75,y+160-swing),(x+95,y+230-swing))]
    for a,b,c in arms:
        d.line((a,b,c),fill=(12,17,25),width=12,joint="curve")
        d.ellipse((c[0]-6,c[1]-6,c[0]+6,c[1]+6),fill=(246,246,242),outline=(12,17,25),width=2)
    if pose=="sit":
        legs=[(hip,(x-60,y+300),(x-125,y+300)),(hip,(x+65,y+290),(x+145,y+290))]
    else:
        sw=math.sin(phase*math.pi*2)*45 if pose=="walk" else 0
        legs=[(hip,(x-45+sw,y+296),(x-65+sw,y+426)),(hip,(x+45-sw,y+296),(x+65-sw,y+426))]
    for a,b,c in legs:
        d.line((a,b,c),fill=(12,17,25),width=14,joint="curve")
        d.line((c[0],c[1],c[0]+28,c[1]),fill=(246,246,242),width=12)

def objects(d,sc):
    if sc<3:
        d.rounded_rectangle((470,480,610,660),18,fill=(235,232,218),outline=(25,29,38),width=4)
        d.line((495,525,580,525),fill=(70,75,85),width=4); d.line((495,560,570,560),fill=(70,75,85),width=4)
    if 3<=sc<=9:
        d.polygon([(245,825),(360,790),(470,825),(360,865)],fill=(226,218,194),outline=(35,30,25))
        for k in range(4): d.line((275,824+k*7,350,810+k*7),fill=(90,85,75),width=2)
    if sc==10:
        d.rectangle((160,300,560,760),fill=(233,227,211),outline=(40,38,35),width=5)
        for i in range(8): d.line((205,365+i*42,500,365+i*42),fill=(100,100,95),width=3)
    if sc==11:
        d.rectangle((80,950,640,1020),fill=(115,86,60),outline=(20,20,25),width=5)
        d.rectangle((275,890,445,950),fill=(232,225,207),outline=(30,30,30),width=3)

def frame(n):
    t=n/FPS; sc=min(14,int(t/4)); local=(t-sc*4)/4
    im=bg(sc).copy(); d=ImageDraw.Draw(im,"RGBA"); objects(d,sc)
    if sc in (0,1,2,11):
        for j in range(65):
            x=(j*97+int(t*155))%W; y=(j*173+int(t*430))%H
            d.line((x,y,x-9,y+24),fill=(150,185,220,75),width=2)
    poses=["sad","walk","sad","sit","sit","study","study","study","study","walk","study","exam","stand","happy","stand"]
    xys=[(330,430),(300+int(180*local),430),(360,430),(360,430),(360,430),(360,410),(360,410),(360,410),(360,410),(250+int(220*local),410),(360,360),(360,390),(360,350),(360,350),(360,345)]
    x,y=xys[sc]; y+=int(math.sin(local*math.pi*2)*5)
    stick(d,x,y,poses[sc],local)
    if sc in (0,1,2): d.rectangle((0,0,W,H),outline=(0,0,0,30),width=30)
    txt=lines[sc]; tw=d.textbbox((0,0),txt,font=small)[2]
    alpha=int(255*min(1,local*5,(1-local)*5))
    d.rounded_rectangle((35,1110,685,1185),16,fill=(3,8,17,95))
    d.text(((W-tw)//2,1130),txt,font=small,fill=(255,255,255,alpha),stroke_width=1,stroke_fill=(0,0,0,alpha))
    d.text((32,35),"JR",font=ImageFont.truetype(FONT_B,34),fill=(245,245,245,170))
    d.text((315,610),"JR",font=ImageFont.truetype(FONT_B,56),fill=(255,255,255,16))
    zoom=1+0.025*math.sin(local*math.pi)
    if zoom>1:
        nw,nh=int(W/zoom),int(H/zoom); left=(W-nw)//2; top=(H-nh)//2
        im=im.crop((left,top,left+nw,top+nh)).resize((W,H),Image.Resampling.LANCZOS)
    return im

cmd=["ffmpeg","-y","-f","rawvideo","-pix_fmt","rgb24","-s",f"{W}x{H}","-r",str(FPS),"-i","-","-an","-c:v","libx264","-preset","ultrafast","-crf","19","-pix_fmt","yuv420p","-movflags","+faststart",OUT]
p=subprocess.Popen(cmd,stdin=subprocess.PIPE,stderr=subprocess.PIPE)
for n in range(DUR*FPS): p.stdin.write(frame(n).tobytes())
p.stdin.close(); err=p.stderr.read().decode(errors="replace"); rc=p.wait()
if rc: print(err[-4000:]); sys.exit(rc)
print(f"Rendered silent {DUR}s MP4: {OUT}")
