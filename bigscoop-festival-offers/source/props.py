import bpy,sys,math,random
from mathutils import Vector,noise,Euler
which=sys.argv[-1]; random.seed(4)
bpy.ops.wm.read_factory_settings(use_empty=True)
sc=bpy.context.scene; sc.render.engine='CYCLES'; sc.cycles.samples=110; sc.cycles.use_denoising=True
sc.render.film_transparent=True; sc.render.resolution_x=1000; sc.render.resolution_y=800
sc.view_settings.view_transform='Standard'
w=bpy.data.worlds.new('w'); sc.world=w; w.use_nodes=True
bg=w.node_tree.nodes.get('Background') or w.node_tree.nodes.new('ShaderNodeBackground'); bg.inputs[0].default_value=(1,.95,.9,1); bg.inputs[1].default_value=.55
def light(loc,e,s,c=(1,1,1)):
    l=bpy.data.lights.new('l','AREA'); l.energy=e; l.size=s; l.color=c
    o=bpy.data.objects.new('l',l); sc.collection.objects.link(o); o.location=loc; o.rotation_euler=(-Vector(loc)).to_track_quat('-Z','Y').to_euler()
light((-4,-4,6),420,2.5,(1,.95,.86)); light((5,-3,3),130,4); light((1,5,5),350,2)
def mat(name,cols,scale=6,rough=.5,sss=.15,pos=(.3,.7),bump=0,attr=False):
    m=bpy.data.materials.new(name); m.use_nodes=True; n=m.node_tree.nodes; L=m.node_tree.links
    p=next(x for x in n if x.type=='BSDF_PRINCIPLED'); p.inputs['Roughness'].default_value=rough
    p.inputs['Subsurface Weight'].default_value=sss; p.inputs['Subsurface Scale'].default_value=.08; p.inputs['Subsurface Radius'].default_value=(1,.5,.2)
    r=n.new('ShaderNodeValToRGB'); r.color_ramp.elements[0].position=pos[0]; r.color_ramp.elements[1].position=pos[1]
    r.color_ramp.elements[0].color=(*cols[0],1); r.color_ramp.elements[1].color=(*cols[1],1)
    if attr:
        a=n.new('ShaderNodeAttribute'); a.attribute_name='h'; L.new(a.outputs['Fac'],r.inputs[0])
    else:
        t=n.new('ShaderNodeTexNoise'); t.inputs['Scale'].default_value=scale; t.inputs['Detail'].default_value=6
        c=n.new('ShaderNodeTexCoord'); L.new(c.outputs['Object'],t.inputs['Vector']); L.new(t.outputs[0],r.inputs[0])
        if bump:
            b=n.new('ShaderNodeBump'); b.inputs['Strength'].default_value=bump; b.inputs['Distance'].default_value=.03; L.new(t.outputs[0],b.inputs['Height']); L.new(b.outputs[0],p.inputs['Normal'])
    L.new(r.outputs[0],p.inputs['Base Color']); return m
def crumb(o,amp=.05,f=9,big=.05):
    me=o.data; s=Vector((random.random()*50,)*3); vals=[]
    ns=[v.normal.copy() for v in me.vertices]
    for v,nn in zip(me.vertices,ns):
        d,_=noise.voronoi(v.co*f+s); a=max(0,.75-d[0]); b=noise.noise(v.co*2.2+s); c=noise.noise(v.co*f*3+s)
        h=a*1.1+c*.25; v.co+=nn*(amp*h+big*b); vals.append(min(1,max(0,h*.75+.12+b*.35)))
    at=me.attributes.new('h','FLOAT','POINT'); at.data.foreach_set('value',vals)
def smooth(o):
    for p in o.data.polygons: p.use_smooth=True
def seg(o,ax=None): pass
gold=mat('gold',((.36,.10,.012),(.93,.48,.10)),attr=True,rough=.55,sss=.2,pos=(.05,.75))
def torus(loc,rot,R=1,r=.27):
    bpy.ops.mesh.primitive_torus_add(major_segments=420,minor_segments=130,major_radius=R,minor_radius=r)
    o=bpy.context.object; crumb(o); smooth(o); o.data.materials.append(gold); o.location=loc; o.rotation_euler=rot; return o
def ball(loc,r=.62,cut=False):
    bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=8 if not cut else 7,radius=r); o=bpy.context.object; crumb(o,.05,9,.04); smooth(o); o.data.materials.append(gold); o.location=loc; o.rotation_euler=(random.random()*6,)*3; return o
def cube(size,loc,rot=(0,0,0),bev=.05,m=None,sub=0):
    bpy.ops.mesh.primitive_cube_add(size=1); o=bpy.context.object; o.scale=size; bpy.ops.object.transform_apply(location=False,rotation=False,scale=True)
    b=o.modifiers.new('b','BEVEL'); b.width=bev; b.segments=4
    if sub:
        rm=o.modifiers.new('r','REMESH'); rm.mode='VOXEL'; rm.voxel_size=sub
    bpy.ops.object.convert(target='MESH'); o=bpy.context.object; smooth(o); o.location=loc; o.rotation_euler=rot
    if m:o.data.materials.append(m)
    return o
cam=(0,-9,4.2); tgt=(0,0,.75); ortho=5
if which=='rings':
    torus((-.85,.1,.28),(0.04,0,0)); torus((.95,.0,.28),(0,.05,1)); torus((.05,.55,.80),(.1,-.05,2),.98); torus((.0,.25,1.33),(-.05,.1,.5),.92)
    torus((.95,-1.0,.85),(1.2,.12,.25),.82,.24); torus((-1.3,-1.05,.82),(1.15,-.1,-.35),.78,.24); ortho=5.2; tgt=(0,0,.72)
elif which=='shots':
    for p in [(-1.2,.2,.6),(0,.45,.6),(1.2,.25,.6),(-.62,-.6,.58),(-.6,.35,1.5),(.6,.38,1.5),(0,.35,2.35)]: ball(p)
    # halved one with molten cheese
    o=ball((0,0,0),.66); 
    o.rotation_euler=(0,0,0)
    o.location=(.72,-.8,.6)
    bpy.ops.mesh.primitive_cube_add(size=3); c=bpy.context.object; c.location=(.72+.15,-.8-1.5-.02,.6+.25); c.rotation_euler=(-.35,0,.12); 
    m=o.modifiers.new('x','BOOLEAN'); m.object=c; m.operation='DIFFERENCE'; bpy.context.view_layer.objects.active=o; bpy.ops.object.modifier_apply(modifier='x'); bpy.data.objects.remove(c)
    ch=mat('ch',((.95,.42,.02),(1,.70,.12)),3,.22,.4,bump=.3)
    bpy.ops.mesh.primitive_uv_sphere_add(segments=96,ring_count=48,radius=.53); k=bpy.context.object; k.scale=(1,.35,1)
    bpy.ops.object.transform_apply(location=False,rotation=False,scale=True)
    for v in k.data.vertices: v.co+=v.normal*.05*noise.noise(v.co*3)
    smooth(k); k.data.materials.append(ch); k.location=(.74,-.83,.6); k.rotation_euler=(-.35,0,.12)
    ortho=4.6; tgt=(0,0,1.25)
elif which=='brownie':
    br=mat('br',((.035,.010,.004),(.15,.05,.018)),7,.6,.05,bump=.9)
    top=mat('top',((.06,.018,.007),(.27,.10,.04)),3.5,.28,.05,bump=.5)
    sauce=mat('s',((.02,.006,.002),(.045,.013,.005)),2,.08,0)
    for loc,rz in [((-.35,.3,.45),.45),((.25,.05,1.32),.75)]:
        o=cube((2.1,2.1,.82),loc,(0,0,rz),.1,br,.022)
        o.data.materials.append(top); s=Vector((random.random()*20,)*3)
        for v,n in [(v,v.normal.copy()) for v in o.data.vertices]:
            if n.z>.7:
                d,_=noise.voronoi(v.co*2.6+s); v.co.z+=.05*noise.noise(v.co*2+s)-.07*max(0,1-(d[1]-d[0])*9)
            else: v.co+=n*(.09*noise.noise(v.co*4+s)+.05*noise.noise(v.co*13+s))
        for p in o.data.polygons: p.material_index=1 if p.normal.z>.6 else 0
    # chocolate sauce puddle and drips
    mb=bpy.data.metaballs.new('mb'); mb.resolution=.035; mb.render_resolution=.025; ob=bpy.data.objects.new('mb',mb); sc.collection.objects.link(ob); mb.materials.append(sauce)
    R=Euler((0,0,.75)).to_matrix()
    def el(x,y,z,r):
        e=mb.elements.new(); e.co=R@Vector((x,y,z))+Vector((.25,.05,1.32)); e.radius=r
    for i in range(26):
        a=i*.62; q=.13*math.sqrt(i)*1.15; el(q*math.cos(a),q*math.sin(a),.43,.30)
    for x in (-.55,-.05,.45):
        L=random.uniform(.35,.75)
        for t in range(9): el(x,-.7-.05*t,.43,.24)
        for t in range(int(L/.05)): el(x,-1.10,.40-.05*t,.19)
        el(x,-1.12,.40-L,.25)
    for y in (-.35,.25):
        L=random.uniform(.35,.7)
        for t in range(9): el(-.7-.05*t,y,.43,.24)
        for t in range(int(L/.05)): el(-1.10,y,.40-.05*t,.19)
        el(-1.12,y,.40-L,.25)
    ortho=4.3; tgt=(0,0,.95)
elif which=='fries':
    fm=mat('f',((.88,.44,.07),(1,.72,.25)),2.5,.38,.25,bump=.25)
    pap=mat('p',((.93,.93,.95),(.97,.97,.98)),2,.6,0)
    # carton: tapered open box
    b,t,h=.95,1.35,1.75; dy=.45; dt=.62
    v=[(-b,-dy,0),(b,-dy,0),(b,dy,0),(-b,dy,0),(-t,-dt,h),(t,-dt,h),(t,dt,h+.5),(-t,dt,h+.5)]
    # curved front lip
    N=24; V=[];F=[]
    for i in range(N+1):
        u=i/N*2-1; V+=[(b*u,-dy,0),(t*u,-dt,h-.38*(1-u*u))]
    for i in range(N): F.append((2*i,2*i+2,2*i+3,2*i+1))
    k=len(V); V+=[(-b,dy,0),(-t,dt,h+.35),(b,dy,0),(t,dt,h+.35)]
    F+=[(0,1,k+1,k),(2*N,k+2,k+3,2*N+1),(k,k+1,k+3,k+2)]
    me=bpy.data.meshes.new('c'); me.from_pydata(V,[],F); o=bpy.data.objects.new('c',me); sc.collection.objects.link(o); me.materials.append(pap)
    s=o.modifiers.new('s','SOLIDIFY'); s.thickness=.03
    for r in range(4):
        n=11
        for i in range(n):
            u=(i+.5*(r%2))/(n-1)*2-1; L=random.uniform(1.5,1.95)
            x=u*.98; y=-.30+r*.2; hgt=1.95+r*.17-.22*abs(u)
            o=cube((.2,.2,L),(x*1.08,y,hgt+random.uniform(-.1,.12)),(random.uniform(-.04,.04),u*.2+random.uniform(-.05,.05),random.uniform(-.5,.5)),.035,fm)
            for vv in o.data.vertices: vv.co.x+=.12*u*(vv.co.z/L*2)**2*random.choice((1,1.02))
    cam=(0,-9,2.6); tgt=(0,0,1.45); ortho=4.6; sc.render.resolution_y=1000
c=bpy.data.cameras.new('c'); co=bpy.data.objects.new('c',c); sc.collection.objects.link(co); co.location=cam; co.rotation_euler=(Vector(tgt)-Vector(cam)).to_track_quat('-Z','Y').to_euler()
c.type='ORTHO'; c.ortho_scale=ortho; sc.camera=co
sc.render.filepath=f'/tmp/claude-0/s/392741809174/scratchpad/r/{which}.png'; bpy.ops.render.render(write_still=True)
