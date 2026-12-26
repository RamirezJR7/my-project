"""frame f from its rendered neighbours: each neighbour is moved with the real camera (homography of the desk plane), then blended"""
import json,sys,numpy as np
from PIL import Image
P=json.load(open('proj2.json')); w,h=1280,720
def pr(i,X):
    m=np.array(P['cam'][i][:3]); c=X@m[:,:3].T+m[:,3]; z=-c[:,2]; return np.stack([w/2+c[:,0]/z*42/36*w,h/2-c[:,1]/z*42/36*w],1)
def hom(src,dst):
    A=[];B=[]
    for (x,y),(u,v) in zip(dst,src): A+=[[x,y,1,0,0,0,-u*x,-u*y],[0,0,0,x,y,1,-v*x,-v*y]]; B+=[u,v]
    return np.linalg.solve(np.array(A,float),np.array(B,float))
def ground(i):      # four desk points under the frame corners
    m=np.array(P['cam'][i][:3]); R=m[:,:3]; C=-R.T@m[:,3]; o=[]
    for x,y in((.15,.3),(.85,.3),(.85,.95),(.15,.95)):
        d=R.T@np.array([(x-.5)*36/42,-(y-.5)*36/42*h/w,-1]); o.append(C+d*(.05-C[2])/d[2])
    return np.array(o)
def make(f,a,b,src='fr2'):
    G=ground(f); q=pr(f,G); out=0
    for g,k in((a,(b-f)/(b-a)),(b,(f-a)/(b-a))):
        im=Image.open(f'{src}/{g:04d}.png').convert('RGB'); s=pr(g,G); W=np.asarray(im.transform((w,h),Image.PERSPECTIVE,hom(s,q),Image.BICUBIC),np.float32)
        M=np.asarray(Image.new('L',(w,h),255).transform((w,h),Image.PERSPECTIVE,hom(s,q),Image.NEAREST))[...,None]>0; W=np.where(M,W,np.asarray(im,np.float32)); out=out+W*k
    return np.clip(out,0,255)
if __name__=='__main__':
    for f in map(int,sys.argv[1:]):
        r=np.asarray(Image.open(f'fr2/{f:04d}.png').convert('RGB'),np.float32); m=make(f,f-4,f+4); nb=np.asarray(Image.open(f'fr2/{f-4:04d}.png').convert('RGB'),np.float32); d=abs(m-r)
        print(f,'speed',round(P['speed'][f],2),'error mean',round(d.mean(),2),'99.9%',round(np.percentile(d,99.9),1),'| just holding the old frame: mean',round(abs(nb-r).mean(),2),'99.9%',round(np.percentile(abs(nb-r),99.9),1)); Image.fromarray(np.concatenate([r,m],1).astype('uint8')).save(f'out/i_{f}.png')
