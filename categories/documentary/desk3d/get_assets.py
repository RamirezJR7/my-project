"""download the scanned models, wood and light maps (Poly Haven, CC0) into $ASSETS"""
import json,os,sys,subprocess,concurrent.futures as cf
R=os.environ.get('ASSETS','ph/a').rstrip('/')+'/'; UA='asset-fetch/1.0'; jobs=[]
def api(a): return json.loads(subprocess.run(['curl','-s','--retry','3','-A',UA,f'https://api.polyhaven.com/files/{a}'],capture_output=True).stdout)
def add(u,p,size=None): jobs.append((u,p,size))
M=dict(tea_set_01='2k',vintage_pocket_watch='2k',round_spectacles='1k',book_encyclopedia_set_01='2k',stationery_supplies='1k',Camera_01='2k',chess_set='2k',binder_notebook='2k',mantel_clock_01='1k',classic_laptop='2k',lightbulb_01='1k',magnifying_glass_01='1k',desk_lamp_arm_01='1k')
def model(x):
    a,r=x; j=api(a); g=j['gltf'][r]['gltf']; o=[(g['url'],R+a+'/'+os.path.basename(g['url']),g['size'])]
    for n,f in g['include'].items():
        assert '..' not in n and not n.startswith('/'); o.append((f['url'],R+a+'/'+n,f['size']))
    return o
def tex(x):
    a,r=x; j=api(a); o=[]
    for k in('Diffuse','nor_gl','Rough','Displacement','AO'):
        if k in j: 
            f=j[k][r]; f=f.get('jpg') or f.get('png'); o.append((f['url'],R+a+'/'+k+os.path.splitext(f['url'])[1],f['size']))
    return o
def hd(x): a,r=x; f=api(a)['hdri'][r]['exr' if 'exr' in api(a)['hdri'][r] else 'hdr']; return [(f['url'],R+a+os.path.splitext(f['url'])[1],f['size'])]
with cf.ThreadPoolExecutor(8) as ex:
    for f,L in((model,M.items()),(tex,dict(wood_table_worn='4k',wood_table_001='4k',dark_wood='2k').items()),(hd,dict(reading_room='2k',old_room='2k').items())):
        for o in ex.map(f,L): jobs+=o
    def dl(j):
        u,p,s=j; os.makedirs(os.path.dirname(p),exist_ok=True)
        if os.path.exists(p) and os.path.getsize(p)==s: return 0
        subprocess.run(['curl','-s','--retry','3','-A',UA,u,'-o',p]); return abs(os.path.getsize(p)-s) if os.path.exists(p) else -1
    r=list(ex.map(dl,jobs)); print(len(jobs),'files',sum(j[2] for j in jobs)//2**20,'MB; bad',[j[1] for j,k in zip(jobs,r) if k])
