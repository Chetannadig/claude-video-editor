# Cheese pull: the pizza photo on a real 3D pie; one slice lifts with melting strands.
import bpy,sys,math,random
import numpy as np
from mathutils import Vector,noise,Matrix
args=sys.argv[1:]; OUT=args[0]; F0,F1,STEP=int(args[1]),int(args[2]),int(args[3]); SCALE=int(args[4]); SAMP=int(args[5])
IMG='/home/user/claude-video-editor/bigscoop-offers-v3/source/img/f4.webp'
random.seed(3)
bpy.ops.wm.read_factory_settings(use_empty=True)
sc=bpy.context.scene; sc.render.engine='CYCLES'; sc.cycles.samples=SAMP; sc.cycles.use_denoising=True; sc.cycles.max_bounces=5
sc.render.resolution_x=1080; sc.render.resolution_y=1920; sc.render.resolution_percentage=SCALE
sc.view_settings.view_transform='Standard'; sc.render.use_persistent_data=True; sc.render.threads_mode='FIXED'; sc.render.threads=int(args[6]) if len(args)>6 else 4
w=bpy.data.worlds.new('w'); sc.world=w; w.use_nodes=True
bg=w.node_tree.nodes.get('Background') or w.node_tree.nodes.new('ShaderNodeBackground'); bg.inputs[0].default_value=(1,.86,.74,1); bg.inputs[1].default_value=.35
def light(loc,e,s,c,t=(0,0,0)):
    l=bpy.data.lights.new('l','AREA'); l.energy=e; l.size=s; l.color=c
    o=bpy.data.objects.new('l',l); sc.collection.objects.link(o); o.location=loc; o.rotation_euler=(Vector(t)-Vector(loc)).to_track_quat('-Z','Y').to_euler()
light((-2.5,3.5,3.2),210,1.6,(1,.90,.74)); light((3,1.5,2.5),70,2.5,(1,.95,.9)); light((0,-4,3),60,3,(1,.92,.85))
def principled(name,rough=.5,sss=0):
    m=bpy.data.materials.new(name); m.use_nodes=True; p=next(n for n in m.node_tree.nodes if n.type=='BSDF_PRINCIPLED')
    p.inputs['Roughness'].default_value=rough; p.inputs['Subsurface Weight'].default_value=sss; p.inputs['Subsurface Radius'].default_value=(1,.55,.2); p.inputs['Subsurface Scale'].default_value=.05
    return m,p
im=bpy.data.images.load(IMG); W,H=im.size; px=np.array(im.pixels[:],np.float32).reshape(H,W,4)
def box(a,k):
    for ax in(0,1):
        c=np.cumsum(np.pad(a,[(k+1,k) if i==ax else (0,0) for i in range(a.ndim)],mode='edge'),axis=ax); n=2*k+1
        a=(np.take(c,range(n,c.shape[ax]),ax)-np.take(c,range(0,c.shape[ax]-n),ax))/n
    return a
al=(px[...,3:]>.97).astype(np.float64); out=px[...,:3]*al; fil=np.zeros_like(out); ok=al.copy(); res=out.copy()
for k in(4,10,24,60):
    w_=box(al,k); c_=box(out,k)/np.maximum(w_,1e-4); m=(ok<.5)&(w_>.02); res=np.where(m,c_,res); ok=np.where(m,1,ok)
px[...,:3]=res; px[...,3]=1
im2=bpy.data.images.new('filled',W,H); im2.pixels.foreach_set(px.ravel().astype(np.float32)); im2.pack(); im=im2
def samp(u,v):
    x=min(W-1,max(0,int(u*W))); y=min(H-1,max(0,int(v*H))); return px[y,x]
# smoothed luminance => relief
from functools import lru_cache
lum=px[...,:3].mean(-1)
k=9; pad=np.pad(lum,k,mode='edge'); cs=pad.cumsum(0).cumsum(1); cs=np.pad(cs,((1,0),(1,0))); n=2*k+1
blur=(cs[n:,n:]-cs[:-n,n:]-cs[n:,:-n]+cs[:-n,:-n])/n/n
blur=blur[:H,:W]
pm,pp=principled('pizza',.36,.08); nt=pm.node_tree
tx=nt.nodes.new('ShaderNodeTexImage'); tx.image=im; uv=nt.nodes.new('ShaderNodeUVMap'); nt.links.new(uv.outputs[0],tx.inputs[0]);
hs=nt.nodes.new('ShaderNodeHueSaturation'); hs.inputs['Saturation'].default_value=1.12; hs.inputs['Value'].default_value=1.05
nt.links.new(tx.outputs[0],hs.inputs['Color']); nt.links.new(hs.outputs[0],pp.inputs['Base Color'])
bw=nt.nodes.new('ShaderNodeBump'); bw.inputs['Strength'].default_value=.35; bw.inputs['Distance'].default_value=.02; nt.links.new(tx.outputs[0],bw.inputs['Height']); nt.links.new(bw.outputs[0],pp.inputs['Normal'])
dm,dp=principled('dough',.7,.2); dp.inputs['Base Color'].default_value=(.78,.40,.13,1)
R=1.0; TH=.085; ROT=math.radians(22.5)
def relief(r,a):
    u=.5+.5*.97*r*math.cos(a+ROT); v=.5+.5*.97*r*math.sin(a+ROT)
    b=blur[min(H-1,max(0,int(v*H))),min(W-1,max(0,int(u*W)))]
    crust=.085*math.exp(-((r-.93)/.055)**2)
    edge=max(0,(r-.965)/.035)
    return TH+crust+.05*(b-.55)*(r<.9)-edge*edge*.10,(u,v)
def sector(a0,a1,na,nr,name):
    V=[];U=[];Fc=[];mt=[]
    for i in range(na+1):
        a=a0+(a1-a0)*i/na
        for j in range(nr+1):
            r=R*(j/nr); z,q=relief(r,a); V.append((r*math.cos(a),r*math.sin(a),z)); U.append(q)
    idx=lambda i,j:i*(nr+1)+j
    for i in range(na):
        for j in range(nr): Fc.append((idx(i,j),idx(i,j+1),idx(i+1,j+1),idx(i+1,j))); mt.append(0)
    base=len(V)
    for i in range(na+1):
        a=a0+(a1-a0)*i/na
        for j in range(nr+1):
            r=R*.985*(j/nr); V.append((r*math.cos(a),r*math.sin(a),0)); U.append((.5,.5))
    bi=lambda i,j:base+idx(i,j)
    for i in range(na):
        for j in range(nr): Fc.append((bi(i,j),bi(i+1,j),bi(i+1,j+1),bi(i,j+1))); mt.append(1)
        Fc.append((idx(i,nr),bi(i,nr),bi(i+1,nr),idx(i+1,nr))); mt.append(1)
    for j in range(nr):
        Fc.append((idx(0,j),bi(0,j),bi(0,j+1),idx(0,j+1))); mt.append(1)
        Fc.append((idx(na,j),idx(na,j+1),bi(na,j+1),bi(na,j))); mt.append(1)
    me=bpy.data.meshes.new(name); me.from_pydata(V,[],Fc); ul=me.uv_layers.new(name='UVMap')
    for l in me.loops: ul.data[l.index].uv=U[l.vertex_index]
    me.materials.append(pm); me.materials.append(dm)
    import bmesh; q=bmesh.new(); q.from_mesh(me); bmesh.ops.recalc_face_normals(q,faces=q.faces); q.to_mesh(me); q.free()
    for p,m in zip(me.polygons,mt): p.material_index=m; p.use_smooth=(m==0)
    o=bpy.data.objects.new(name,me); sc.collection.objects.link(o); return o
# slice points to camera (-Y); photo's cuts are about 45 degrees apart
mid=math.radians(-90); hw=math.radians(23)
pie=sector(mid+hw,mid-hw+2*math.pi,300,90,'pie'); sl=sector(mid-hw,mid+hw,60,90,'slice')
# wooden board and red table
tm,tp=principled('table',.45); tp.inputs['Base Color'].default_value=(.50,.035,.018,1)
bpy.ops.mesh.primitive_plane_add(size=40,location=(0,0,-.07)); bpy.context.object.data.materials.append(tm)
bpy.ops.mesh.primitive_plane_add(size=60,location=(0,9,0),rotation=(math.radians(90),0,0)); bpy.context.object.data.materials.append(tm)
light((0,4,5),420,5,(1,.9,.8),(0,9,2.5))
bm,bp=principled('board',.42); n2=bm.node_tree
tc=n2.nodes.new('ShaderNodeTexCoord'); mp=n2.nodes.new('ShaderNodeMapping'); mp.inputs['Scale'].default_value=(9,.55,1); nz=n2.nodes.new('ShaderNodeTexNoise'); nz.inputs['Scale'].default_value=3; nz.inputs['Detail'].default_value=9; nz.inputs['Distortion'].default_value=.6
cr=n2.nodes.new('ShaderNodeValToRGB'); cr.color_ramp.elements[0].color=(.10,.035,.012,1); cr.color_ramp.elements[1].color=(.38,.17,.065,1); cr.color_ramp.elements[0].position=.32; cr.color_ramp.elements[1].position=.68
for a,b in ((tc.outputs['Object'],mp.inputs[0]),(mp.outputs[0],nz.inputs[0]),(nz.outputs[0],cr.inputs[0]),(cr.outputs[0],bp.inputs['Base Color'])): n2.links.new(a,b)
bpy.ops.mesh.primitive_cylinder_add(vertices=180,radius=1.22,depth=.07,location=(0,0,-.035)); b=bpy.context.object; b.data.materials.append(bm); bv=b.modifiers.new('b','BEVEL'); bv.width=.015; bv.segments=3; bv.limit_method='ANGLE'
# cheese
cm,cp=principled('cheese',.25,0); cp.inputs['Base Color'].default_value=(1,.72,.27,1); cp.inputs['Emission Color'].default_value=(1,.55,.12,1); cp.inputs['Emission Strength'].default_value=.16; cp.inputs['Coat Weight'].default_value=.3
cm2=cm
cam=bpy.data.cameras.new('c'); co=bpy.data.objects.new('c',cam); sc.collection.objects.link(co); sc.camera=co; cam.lens=50; cam.dof.use_dof=True; cam.dof.aperture_fstop=2.2
ez=lambda x:0 if x<=0 else 1 if x>=1 else x*x*(3-2*x)
NF=84
strands=[]
for side in(-1,1):
    for i in range(21):
        r=.13+.70*(i+random.uniform(-.3,.3))/21
        strands.append(dict(side=side,r=r,w=random.uniform(.016,.034)*(1.7 if i%4==0 else .85),sag=random.uniform(.5,1.15),snap=random.uniform(.72,1.9),dr=random.uniform(-.05,.05),ph=random.random()*9))
def curve_obj(pts,rad):
    cu=bpy.data.curves.new('s','CURVE'); cu.dimensions='3D'; cu.bevel_depth=1; cu.bevel_resolution=4; cu.use_fill_caps=True
    sp=cu.splines.new('POLY'); sp.points.add(len(pts)-1)
    for p,(v,r) in zip(sp.points,zip(pts,rad)): p.co=(*v,1); p.radius=r
    sp.use_smooth=True; o=bpy.data.objects.new('s',cu); cu.materials.append(cm); sc.collection.objects.link(o); return o
import os
for f in range(F0,F1,STEP):
    if os.path.exists(f'{OUT}/{f:03d}.jpg'): continue
    t=f/(NF-1); pull=.32+.64*(1-(1-t)**1.5)
    # slice: toward camera and up, tip drooping up
    out=.44*pull; up=.84*pull; tilt=math.radians(-8)*pull
    piv=Vector((0,-1,0))
    M=Matrix.Translation(Vector((0.03*math.sin(t*5)*pull,-out,up)))@Matrix.Translation(piv)@Matrix.Rotation(-tilt,4,'X')@Matrix.Rotation(math.radians(4)*pull,4,'Y')@Matrix.Translation(-piv)
    sl.matrix_world=M
    tmp=[]
    for s in strands:
        a=mid+s['side']*hw; r=s['r']; z,_=relief(r,a); da=s['side']*.045/max(.2,r); A=Vector((r*math.cos(a+da),r*math.sin(a+da),z-.055));
        r2=r+s['dr']; z2,_=relief(max(.05,r2),a); B=M@Vector((r2*math.cos(a-da),r2*math.sin(a-da),z2-.055))
        L=(B-A).length
        if L<.01: continue
        broke=max(0,(pull-s['snap'])/.10)
        n=26; P=[];Q=[]
        thin=1/(1+2.6*L)
        for k in range(n+1):
            u=k/n; p=A.lerp(B,u); sag=s['sag']*.22*L*(4*u*(1-u))*min(1,L*1.5); p=p+Vector((.012*math.sin(u*6+s['ph'])*L,0,-sag)); p.z=max(p.z,.012 if p.y>-1.2 else -.05)
            neck=1+2.2*min(1,L*3)*(abs(2*u-1))**7; lump=1+.22*noise.noise(Vector((u*5,s['ph'],t*1.2)))
            P.append(p); Q.append(min(.047,s['w']*thin*neck*lump))
        if broke>0:
            g=min(.48,.06+.42*ez(broke)); k1=int(n*(.5-g)); k2=int(n*(.5+g))
            for lo,hi,tip in((0,k1,1),(k2,n,0)):
                if hi-lo<2: continue
                q=Q[lo:hi+1]; m=len(q); q=[v*(1-.85*((i/(m-1)) if tip else 1-i/(m-1))**3) for i,v in enumerate(q)]; tmp.append(curve_obj(P[lo:hi+1],q))
        else: tmp.append(curve_obj(P,Q))
    # camera pushes in
    e=ez(t); loc=Vector((.50-.62*e,-3.35-.10*e,2.35-.85*e)); tgt=Vector((0,-.45-.25*pull,.22+.36*pull))
    co.location=loc; co.rotation_euler=(tgt-loc).to_track_quat('-Z','Y').to_euler(); cam.dof.focus_distance=(Vector((0,-.70-.25*pull,.1+.35*pull))-loc).length
    sc.render.filepath=f'{OUT}/{f:03d}.jpg'; sc.render.image_settings.file_format='JPEG'; sc.render.image_settings.quality=95
    bpy.ops.render.render(write_still=True)
    for o in tmp:
        c=o.data; bpy.data.objects.remove(o); bpy.data.curves.remove(c)
