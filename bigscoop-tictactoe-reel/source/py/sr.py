import torch,torch.nn as nn,torch.nn.functional as F,cv2,numpy as np,sys,os
torch.set_num_threads(int(os.environ.get('T','4')))
class RDB(nn.Module):
    def __init__(s,n=64,g=32):
        super().__init__()
        for i in range(5): setattr(s,f'conv{i+1}',nn.Conv2d(n+i*g,g if i<4 else n,3,1,1))
    def forward(s,x):
        f=[x]
        for i in range(4): f.append(F.leaky_relu(getattr(s,f'conv{i+1}')(torch.cat(f,1)),.2))
        return s.conv5(torch.cat(f,1))*.2+x
class RRDB(nn.Module):
    def __init__(s): 
        super().__init__(); s.rdb1,s.rdb2,s.rdb3=RDB(),RDB(),RDB()
    def forward(s,x): return s.rdb3(s.rdb2(s.rdb1(x)))*.2+x
class Net(nn.Module):
    def __init__(s):
        super().__init__(); c=lambda a,b:nn.Conv2d(a,b,3,1,1)
        s.conv_first=c(3,64); s.body=nn.Sequential(*[RRDB() for _ in range(23)]); s.conv_body=c(64,64)
        s.conv_up1=c(64,64);s.conv_up2=c(64,64);s.conv_hr=c(64,64);s.conv_last=c(64,3)
    def forward(s,x):
        f=s.conv_first(x); f=f+s.conv_body(s.body(f)); l=lambda t:F.leaky_relu(t,.2)
        f=l(s.conv_up1(F.interpolate(f,scale_factor=2))); f=l(s.conv_up2(F.interpolate(f,scale_factor=2)))
        return s.conv_last(l(s.conv_hr(f)))
class VGG(nn.Module):
    def __init__(s):
        super().__init__(); b=[nn.Conv2d(3,64,3,1,1),nn.PReLU(64)]
        for _ in range(32): b+=[nn.Conv2d(64,64,3,1,1),nn.PReLU(64)]
        b.append(nn.Conv2d(64,48,3,1,1)); s.body=nn.ModuleList(b)
    def forward(s,x):
        o=x
        for m in s.body:o=m(o)
        return F.pixel_shuffle(o,4)+F.interpolate(x,scale_factor=4)
kind,outdir,scale=sys.argv[1],sys.argv[2],float(sys.argv[3])
net=(Net if kind=='x4plus' else VGG)()
sd=torch.load(f'dl/{kind}.pth',map_location='cpu',weights_only=True); net.load_state_dict(sd.get('params_ema',sd.get('params'))); net.eval()
os.makedirs(outdir,exist_ok=True)
for p in sys.argv[4:]:
    im=cv2.imread(p)[:,:,::-1].astype(np.float32)/255; h,w=im.shape[:2]; out=np.zeros((h*4,w*4,3),np.float32); T,P=256,12
    x=torch.from_numpy(im.copy()).permute(2,0,1)[None]
    with torch.inference_mode():
        for y in range(0,h,T):
            for q in range(0,w,T):
                a,b,c,d=max(0,y-P),min(h,y+T+P),max(0,q-P),min(w,q+T+P)
                r=net(x[:,:,a:b,c:d])[0].permute(1,2,0).numpy(); ye,xe=min(h,y+T),min(w,q+T)
                out[y*4:ye*4,q*4:xe*4]=r[(y-a)*4:(ye-a)*4,(q-c)*4:(xe-c)*4]
    o=(out.clip(0,1)*255).round().astype(np.uint8)[:,:,::-1]
    if scale!=4: o=cv2.resize(o,None,fx=scale/4,fy=scale/4,interpolation=cv2.INTER_AREA)
    cv2.imwrite(f'{outdir}/{os.path.basename(p)}',o); print(p,flush=True)
