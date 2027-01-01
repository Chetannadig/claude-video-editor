# usage: snack.py mode out f0 f1 step scale samples threads ; mode = split | ring | shot | fry | pearl
import bpy,sys,os,math,random,bmesh
from mathutils import Vector,noise,Matrix,Euler
MODE,OUT=sys.argv[1:3]; F0,F1,STEP,SCALE,SAMP,THR=map(int,sys.argv[3:9])
random.seed(5)
bpy.ops.wm.read_factory_settings(use_empty=True)
sc=bpy.context.scene; sc.render.engine='CYCLES'; sc.cycles.samples=SAMP; sc.cycles.use_denoising=True; sc.cycles.max_bounces=5; sc.render.use_persistent_data=True
sc.render.threads_mode='FIXED'; sc.render.threads=THR; sc.view_settings.view_transform='Standard'; sc.render.resolution_percentage=SCALE
w=bpy.data.worlds.new('w'); sc.world=w; w.use_nodes=True
bg=w.node_tree.nodes.get('Background') or w.node_tree.nodes.new('ShaderNodeBackground'); bg.inputs[0].default_value=(1,.88,.78,1); bg.inputs[1].default_value=.3 if MODE=='split' else .55
def light(loc,e,s,c,t=(0,0,0)):
    l=bpy.data.lights.new('l','AREA'); l.energy=e; l.size=s; l.color=c
    o=bpy.data.objects.new('l',l); sc.collection.objects.link(o); o.location=loc; o.rotation_euler=(Vector(t)-Vector(loc)).to_track_quat('-Z','Y').to_euler()
def pm(name,col,rough=.5,sss=0,emit=0):
    m=bpy.data.materials.new(name); m.use_nodes=True; p=next(n for n in m.node_tree.nodes if n.type=='BSDF_PRINCIPLED')
    p.inputs['Base Color'].default_value=(*col,1); p.inputs['Roughness'].default_value=rough; p.inputs['Subsurface Weight'].default_value=sss; p.inputs['Subsurface Radius'].default_value=(1,.5,.2); p.inputs['Subsurface Scale'].default_value=.08
    p.inputs['Emission Color'].default_value=(*col,1); p.inputs['Emission Strength'].default_value=emit; return m,p
gold,gp=pm('gold',(.8,.4,.1),.5,.15); nt=gold.node_tree; at=nt.nodes.new('ShaderNodeAttribute'); at.attribute_name='h'; cr=nt.nodes.new('ShaderNodeValToRGB')
cr.color_ramp.elements[0].position=.05; cr.color_ramp.elements[1].position=.75; cr.color_ramp.elements[0].color=(.36,.10,.012,1); cr.color_ramp.elements[1].color=(.95,.50,.11,1)
nt.links.new(at.outputs['Fac'],cr.inputs[0]); nt.links.new(cr.outputs[0],gp.inputs['Base Color'])
cheese,cp=pm('cheese',(1,.66,.16),.2,0,.14); cp.inputs['Coat Weight'].default_value=.4
def crumb(o,amp=.05,f=9,big=.05):
    me=o.data; s=Vector((random.random()*50,)*3); vals=[]; ns=[v.normal.copy() for v in me.vertices]
    for v,nn in zip(me.vertices,ns):
        d,_=noise.voronoi(v.co*f+s); a=max(0,.75-d[0]); b=noise.noise(v.co*2.2+s); c=noise.noise(v.co*f*3+s); h=a*1.1+c*.25
        if MODE!='split':  # loose pieces: jagged flakes of several sizes, dark fried valleys
            e,_=noise.voronoi(v.co*f*2.1+s*2,distance_metric='CHEBYCHEV'); g=.5+.5*noise.noise(v.co*f*.45+s*3); h=(a*1.0*g+max(0,.7-e[0])*.55)+c*.45-.12
        v.co+=nn*(amp*h+big*b); vals.append(min(1,max(0,h*.75+.12+b*.35)))
    me.attributes.new('h','FLOAT','POINT').data.foreach_set('value',vals)
    for p in me.polygons: p.use_smooth=True
def ball(r=.62,sub=7):
    bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=sub,radius=r); o=bpy.context.object; crumb(o,.05,9,.04); o.data.materials.append(gold); return o
def ring(R=1,r=.27):
    bpy.ops.mesh.primitive_torus_add(major_segments=300,minor_segments=90,major_radius=R,minor_radius=r); o=bpy.context.object; crumb(o); o.data.materials.append(gold); return o
cam=bpy.data.cameras.new('c'); co=bpy.data.objects.new('c',cam); sc.collection.objects.link(co); sc.camera=co
def look(loc,t): co.location=loc; co.rotation_euler=(Vector(t)-Vector(loc)).to_track_quat('-Z','Y').to_euler()
ez=lambda x:0 if x<=0 else 1 if x>=1 else x*x*(3-2*x)
if MODE!='split':
    sc.render.film_transparent=True; sc.render.resolution_x=sc.render.resolution_y=800
    light((-4,-4,6),420,2.5,(1,.95,.86)); light((5,-3,3),130,4,(1,1,1)); light((1,5,5),350,2,(1,1,1))
    look((0,-9,2.2),(0,0,0)); cam.lens=100
    if MODE=='ring': o=ring(.92,.27)
    elif MODE=='shot': o=ball(.95,7)
    elif MODE=='fry':
        m,p=pm('fry',(1,.62,.17),.4,.25); bpy.ops.mesh.primitive_cube_add(size=1); o=bpy.context.object; o.scale=(.36,.36,3.0); bpy.ops.object.transform_apply(location=False,rotation=False,scale=True)
        b=o.modifiers.new('b','BEVEL'); b.width=.05; b.segments=4; s_=o.modifiers.new('s','SUBSURF'); s_.subdivision_type='SIMPLE'; s_.levels=s_.render_levels=5; bpy.ops.object.convert(target='MESH'); o=bpy.context.object
        ns=[v.normal.copy() for v in o.data.vertices]
        for v,nn in zip(o.data.vertices,ns): v.co+=nn*.018*noise.noise(v.co*7); v.co.x+=.10*(v.co.z/1.15)**2
        for q in o.data.polygons: q.use_smooth=True
        o.data.materials.append(m); nt=m.node_tree; nz=nt.nodes.new('ShaderNodeTexNoise'); nz.inputs['Scale'].default_value=3.5; c2=nt.nodes.new('ShaderNodeValToRGB'); bg.inputs[1].default_value=.35; c2.color_ramp.elements[0].color=(.50,.17,.02,1); c2.color_ramp.elements[1].color=(.90,.47,.09,1); c2.color_ramp.elements[0].position=.34; c2.color_ramp.elements[1].position=.56; tc=nt.nodes.new('ShaderNodeTexCoord'); nt.links.new(tc.outputs['Object'],nz.inputs[0]); nt.links.new(nz.outputs[0],c2.inputs[0]); nt.links.new(c2.outputs[0],p.inputs['Base Color'])
    if MODE!='fry':
        bg.inputs[1].default_value=.38; cr.color_ramp.elements[0].color=(.20,.045,.006,1); cr.color_ramp.elements[1].color=(.98,.52,.12,1); cr.color_ramp.elements[1].position=.62; x=cr.color_ramp.elements.new(.34); x.color=(.66,.23,.03,1); gp.inputs['Roughness'].default_value=.42
    N=40
    for f in range(F0,F1,STEP):
        if os.path.exists(f'{OUT}/{f:03d}.png'): continue
        a=2*math.pi*f/N; o.rotation_euler=(a+.7,.45*math.sin(a)+.25,a if MODE!='fry' else .6*math.sin(a)); sc.render.filepath=f'{OUT}/{f:03d}.png'; bpy.ops.render.render(write_still=True)
    sys.exit()
# --- split scene
sc.render.resolution_x=1080; sc.render.resolution_y=1920
light((-3,2.5,3.6),260,1.5,(1,.88,.70)); light((3,1,2.5),90,2,(1,.93,.85)); light((0,-4,3),75,3,(1,.92,.85)); light((0,3.5,4),260,4,(1,.72,.45),(0,8,1.5))
tb,_=pm('table',(.085,.022,.011),.38)
for lo,ro in(((0,0,0),(0,0,0)),((0,8,0),(math.radians(90),0,0))):
    bpy.ops.mesh.primitive_plane_add(size=50,location=lo,rotation=ro); bpy.context.object.data.materials.append(tb)
src=[ball(.62,7) for _ in range(3)]
def inst(o,loc,rot,s=1):
    q=bpy.data.objects.new('i',o.data); sc.collection.objects.link(q); q.location=loc; q.rotation_euler=rot; q.scale=(s,)*3; return q
R=lambda:(random.random()*6,random.random()*6,random.random()*6)
for i,p in enumerate([(-1.25,1.5,.6),(0,1.75,.6),(1.25,1.5,.6),(-.62,1.55,1.58),(.66,1.6,1.58),(.02,1.6,2.5),(-2.2,2.3,.6),(2.3,2.2,.6)]): inst(src[i%3],p,R())
rg=ring(.72,.21); rg.location=(-1.35,.35,.22); rg.rotation_euler=(.05,.05,0); inst(rg,(1.45,.45,.23),(.0,.08,1)); inst(rg,(1.42,.62,.72),(1.15,.1,-.5))
for o in src: o.location=(0,0,-50)
# the torn one: two halves with a cheese core
def half(sg):
    bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=7,radius=.66); o=bpy.context.object; random.seed(11); crumb(o,.05,9,.04); o.data.materials.append(gold)
    m,p=pm('cut',(1,.85,.5),.55,.2); n=m.node_tree; tc=n.nodes.new('ShaderNodeTexCoord'); ln=n.nodes.new('ShaderNodeVectorMath'); ln.operation='LENGTH'; nz=n.nodes.new('ShaderNodeTexNoise'); nz.inputs['Scale'].default_value=9; ad=n.nodes.new('ShaderNodeMath'); ad.operation='MULTIPLY_ADD'; ad.inputs[1].default_value=.10
    rp=n.nodes.new('ShaderNodeValToRGB'); e=rp.color_ramp.elements; e[0].position=.40; e[0].color=(1,.60,.12,1); e[1].position=.46; e[1].color=(1,.84,.50,1); x=e.new(.63); x.color=(.98,.74,.36,1); x=e.new(.66); x.color=(.55,.20,.03,1)
    n.links.new(tc.outputs['Object'],ln.inputs[0]); n.links.new(tc.outputs['Object'],nz.inputs[0]); n.links.new(nz.outputs[0],ad.inputs[0]); n.links.new(ln.outputs['Value'],ad.inputs[2]); n.links.new(ad.outputs[0],rp.inputs[0]); n.links.new(rp.outputs[0],p.inputs['Base Color'])
    bp=n.nodes.new('ShaderNodeBump'); bp.inputs['Strength'].default_value=.6; bp.inputs['Distance'].default_value=.05; n.links.new(nz.outputs[0],bp.inputs['Height']); n.links.new(bp.outputs[0],p.inputs['Normal']); o.data.materials.append(m)
    b=bmesh.new(); b.from_mesh(o.data); g=b.verts[:]+b.edges[:]+b.faces[:]; rr=bmesh.ops.bisect_plane(b,geom=g,plane_co=(0,0,0),plane_no=(sg,0,0),clear_outer=True); ed=[q for q in rr['geom_cut'] if isinstance(q,bmesh.types.BMEdge)]
    fl=bmesh.ops.contextual_create(b,geom=ed);
    for q in fl['faces']: q.material_index=1; q.smooth=False
    b.to_mesh(o.data); b.free()
    # molten core bulging out of the cut
    bpy.ops.mesh.primitive_uv_sphere_add(segments=64,ring_count=32,radius=.37); k=bpy.context.object
    for v in k.data.vertices: v.co+=v.normal*.06*noise.noise(v.co*4+Vector((sg*3,0,0))); v.co.x*=.42
    for q in k.data.polygons: q.use_smooth=True
    k.data.materials.append(cheese); k.parent=o; return o
HL,HR=half(1),half(-1)   # HL keeps x<0
S=[dict(a=random.random()*6.28,r=.31*math.sqrt(random.random()),w=random.uniform(.022,.05)*(1.6 if i%5==0 else 1),sag=random.uniform(.5,1.2),sn=random.uniform(.78,2),ph=random.random()*9) for i in range(20)]
def curve(P,Q):
    cu=bpy.data.curves.new('s','CURVE'); cu.dimensions='3D'; cu.bevel_depth=1; cu.bevel_resolution=4; cu.use_fill_caps=True; sp=cu.splines.new('POLY'); sp.points.add(len(P)-1)
    for p,(v,r) in zip(sp.points,zip(P,Q)): p.co=(*v,1); p.radius=r
    o=bpy.data.objects.new('s',cu); cu.materials.append(cheese); sc.collection.objects.link(o); return o
cam.lens=50; cam.dof.use_dof=True; cam.dof.aperture_fstop=2; NF=60
for f in range(F0,F1,STEP):
    if os.path.exists(f'{OUT}/{f:03d}.jpg'): continue
    t=f/(NF-1); p=ez((t-.08)/.85); base=Vector((0,-.72,.66+.30*p))
    ML=Matrix.Translation(base+Vector((-.66*p,0,.05*p)))@Euler((0,-.16*p,-.62*p)).to_matrix().to_4x4(); MR=Matrix.Translation(base+Vector((.66*p,0,.10*p)))@Euler((0,.16*p,.62*p)).to_matrix().to_4x4()
    HL.matrix_world=ML; HR.matrix_world=MR; tmp=[]
    for s in S:
        q=Vector((0,s['r']*math.cos(s['a']),s['r']*math.sin(s['a']))); A=ML@(q+Vector((.06,0,0))); B=MR@(q+Vector((-.06,0,0))); L=(B-A).length
        if p<.03: continue
        n=26; P=[];Q=[]; br=max(0,(p-s['sn'])/.12)
        for k in range(n+1):
            u=k/n; v=A.lerp(B,u); v.z-=s['sag']*.26*L*4*u*(1-u); v.y-=.04*math.sin(u*5+s['ph'])*L; P.append(v); Q.append(s['w']/(1+1.5*L)*(1+2.4*min(1,2*L)*abs(2*u-1)**5)*(1+.2*noise.noise(Vector((u*5,s['ph'],t)))))
        if br>0:
            g=min(.46,.05+.4*ez(br)); k1=int(n*(.5-g)); k2=int(n*(.5+g))
            for lo,hi,tip in((0,k1,1),(k2,n,0)):
                if hi-lo<2: continue
                z=Q[lo:hi+1]; m=len(z); tmp.append(curve(P[lo:hi+1],[v*(1-.85*((i/(m-1)) if tip else 1-i/(m-1))**3) for i,v in enumerate(z)]))
        else: tmp.append(curve(P,Q))
    e=ez(t); loc=Vector((-.5+.55*e,-6.9+.5*e,2.35-.3*e)); tg=Vector((0,-.1,1.12)); look(loc,tg); cam.dof.focus_distance=(Vector((0,-.85,.9))-loc).length
    sc.render.image_settings.file_format='JPEG'; sc.render.image_settings.quality=95; sc.render.filepath=f'{OUT}/{f:03d}.jpg'; bpy.ops.render.render(write_still=True)
    for o in tmp: c=o.data; bpy.data.objects.remove(o); bpy.data.curves.remove(c)
