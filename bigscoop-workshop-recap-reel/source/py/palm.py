import sys; sys.path.insert(0,'/tmp/claude-0/s/294478665487/scratchpad/w4/py'); from comp import *
def frond2(m,x,y,ang,L,curv,t,ph,pairs=15,wid=.034,sc=1.):
    """one areca-palm frond: a curved rib with long, clearly separated leaflets"""
    n=60; w=np.sin(t/30*.95+ph); a0=np.radians(ang+1.5*w); p=np.array([x,y],float); pts=[p.copy()]; an=[a0]
    for i in range(n): a0+=np.radians(curv)/n*(1+.06*w); p=p+L/n*np.array([np.cos(a0),np.sin(a0)]); pts.append(p.copy()); an.append(a0)
    pts=np.array(pts)
    for j in range(pairs):
        s=.10+.88*j/(pairs-1); i=int(s*n); l=L*.46*np.sin(np.pi*min(1,.16+.80*s))**.8
        for sg in (-1,1):
            a=an[i]+sg*np.radians(62-36*s+1.8*np.sin(t/30*1.35+ph+j*.5)); d=np.array([np.cos(a),np.sin(a)]); o=np.array([-d[1],d[0]]); b=pts[i]; W_=L*wid*(1.-.35*s)
            u=np.linspace(0,1,14); prof=np.sin(np.pi*u**.62)**.9*W_; droop=np.outer(u**2,np.array([0,l*.10])); c=b+np.outer(u*l,d)+droop
            q=np.vstack([c-o*prof[:,None]*.5,(c+o*prof[:,None]*.5)[::-1]]); cv2.fillPoly(m,[np.round(q*16).astype(np.int32)],255,lineType=cv2.LINE_AA,shift=4)
    cv2.polylines(m,[np.round(pts*16).astype(np.int32)],False,255,3,cv2.LINE_AA,4)
def palms2(t):
    a=np.zeros((H//2,W//2),np.uint8); b=np.zeros_like(a)
    frond2(a,600,-60,132,560,30,t,0.); frond2(b,640,190,163,470,-26,t,1.4)
    frond2(a,-70,1010,-52,560,30,t,2.2); frond2(b,-90,800,-20,430,24,t,3.1)
    a=cv2.GaussianBlur(a.astype(np.float32)/255,(0,0),5.0); b=cv2.GaussianBlur(b.astype(np.float32)/255,(0,0),8.5)
    return cv2.resize(1-(1-a*.135)*(1-b*.085),(W,H),interpolation=cv2.INTER_CUBIC)
if __name__=='__main__':
    import comp; comp.palms=palms2; F=[cardframe(t) for t in (1230,1290)]; p=np.dstack([1-palms2(1230)*3]*3); save(W4+'/tst/palm.jpg',cv2.resize(np.hstack([p]+F),None,fx=.6,fy=.6,interpolation=cv2.INTER_AREA))
