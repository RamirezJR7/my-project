import json,sys
P=sys.argv[1]; fixes=json.loads(sys.argv[2])  # {"i":[start,end]}
T=json.load(open(f'{P}/timing.json')); S=T['sentences']
for k,(a,b) in fixes.items():
    s=S[int(k)]; oa,ob=s['start'],s['end']; ws=s['words']; w0=ws[0]['t']; span=max(ob-w0,.1)
    for w in ws: w['t']=round(a+.06+(w['t']-w0)*(b-a-.06)/span,3)
    s['start'],s['end']=a,b
json.dump(T,open(f'{P}/timing.json','w'),ensure_ascii=False,indent=1); print('ok')
