# scanned real things (Poly Haven, CC0; get_assets.py), 1 unit = 10 cm. exec() this inside world.py: it uses M, img, col, D
import glob,re
PHD=os.environ.get('ASSETS',D+'ph/a/'); _imp={}
def model(a):
    if a not in _imp:
        b=set(bpy.data.objects); bpy.ops.import_scene.gltf(filepath=glob.glob(PHD+a+'/*.gltf')[0]); new=[o for o in bpy.data.objects if o not in b]; bpy.context.view_layer.update(); _imp[a]=[(o.name,o.data,o.matrix_world.copy()) for o in new if o.type=='MESH']
        for o in new: bpy.data.objects.remove(o)
    return _imp[a]
def place(a,pat,loc,rz=0,pre=(0,0,0),s=10,idx=0):
    P_=[(n,d,m) for n,d,m in model(a) if re.search(pat,n)]; assert P_,(a,pat); R_=Euler(pre).to_matrix().to_4x4()@Matrix.Scale(s,4); V_=[R_@m@Vector(c) for n,d,m in P_ for c in [v.co for v in list(d.vertices)[::7]]]
    c=Vector(((min(v.x for v in V_)+max(v.x for v in V_))/2,(min(v.y for v in V_)+max(v.y for v in V_))/2,min(v.z for v in V_))); e=bpy.data.objects.new('P_'+a,None); e.location=loc; e.rotation_euler=(0,0,rz); col.objects.link(e)
    for n,d,m in P_: o=bpy.data.objects.new(n,d); o.parent=e; o.matrix_local=Matrix.Translation(-c)@R_@m; col.objects.link(o)
    return e
def pbr(name,folder,size,rough=(.0,1.),bump=.6,tint=(1,1,1),coat=0.,rot=0.):
    m=M(name,coat=coat,coatr=.22); c=m.n('ShaderNodeTexCoord'); mp=m.n('ShaderNodeMapping'); mp.inputs['Scale'].default_value=(1/size,)*3; mp.inputs['Rotation'].default_value=(0,0,rot); m.l(c.outputs['Object'],mp.inputs[0])
    t={k:m.n('ShaderNodeTexImage',image=img(PHD+folder+'/'+k+'.jpg',k!='Diffuse'),projection='FLAT') for k in('Diffuse','nor_gl','Rough','AO')}
    for x in t.values(): m.l(mp.outputs[0],x.inputs[0])
    big=m.n('ShaderNodeTexNoise'); big.inputs['Scale'].default_value=.33; big.inputs['Detail'].default_value=3; m.l(c.outputs['Object'],big.inputs['Vector']); br=m.n('ShaderNodeMapRange'); br.inputs[1].default_value=.3; br.inputs[2].default_value=.7; br.inputs[3].default_value=.72; br.inputs[4].default_value=1.22; m.l(big.outputs[0],br.inputs[0])      # no two metres of a table are the same
    mu=m.n('ShaderNodeMix',data_type='RGBA',blend_type='MULTIPLY'); mu.inputs[0].default_value=1; m.l(t['Diffuse'].outputs[0],mu.inputs[6]); cc=m.n('ShaderNodeCombineColor'); 
    for i in range(3):
        k=m.n('ShaderNodeMath',operation='MULTIPLY'); k.inputs[1].default_value=tint[i]; m.l(br.outputs[0],k.inputs[0]); m.l(k.outputs[0],cc.inputs[i])
    m.l(cc.outputs[0],mu.inputs[7]); m.l(mu.outputs[2],m.b.inputs['Base Color'])
    rr=m.n('ShaderNodeMapRange'); rr.inputs[3].default_value=rough[0]; rr.inputs[4].default_value=rough[1]; m.l(t['Rough'].outputs[0],rr.inputs[0]); m.l(rr.outputs[0],m.b.inputs['Roughness'])
    nm=m.n('ShaderNodeNormalMap'); nm.inputs[0].default_value=bump; m.l(t['nor_gl'].outputs[0],nm.inputs[1]); m.l(nm.outputs[0],m.b.inputs['Normal']); return m
