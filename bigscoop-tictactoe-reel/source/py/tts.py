import sherpa_onnx as so,numpy as np,soundfile as sf,sys
from scipy.signal import resample_poly
S=sys.argv[1]; part=sys.argv[2]; T=S+'/tts/'
def kok():
    d=T+'kokoro-multi-lang-v1_0/'; return so.OfflineTts(so.OfflineTtsConfig(model=so.OfflineTtsModelConfig(kokoro=so.OfflineTtsKokoroModelConfig(model=d+'model.onnx',voices=d+'voices.bin',tokens=d+'tokens.txt',data_dir=d+'espeak-ng-data',dict_dir=d+'dict',lexicon=d+'lexicon-us-en.txt,'+d+'lexicon-zh.txt'),num_threads=2)))
def vck():
    d=T+'vits-vctk/'; return so.OfflineTts(so.OfflineTtsConfig(model=so.OfflineTtsModelConfig(vits=so.OfflineTtsVitsModelConfig(model=d+'vits-vctk.onnx',lexicon=d+'lexicon.txt',tokens=d+'tokens.txt'),num_threads=2)))
ex=[so.SpeakerEmbeddingExtractor(so.SpeakerEmbeddingExtractorConfig(model=T+m,num_threads=1)) for m in ('spk.onnx','spk2.onnx')]
def emb(x,sr):
    o=[]
    for e in ex:
        s=e.create_stream(); s.accept_waveform(sr,x); s.input_finished(); v=np.array(e.compute(s)); o.append(v/np.linalg.norm(v))
    return o
def f0(x,sr):
    r=[]; n=int(.04*sr)
    for i in range(0,len(x)-n,n//2):
        w=x[i:i+n]; 
        if np.sqrt((w**2).mean())<.03: continue
        w=w-w.mean(); a=np.correlate(w,w,'full')[n-1:]; lo,hi=int(sr/400),int(sr/75); k=lo+a[lo:hi].argmax()
        if a[k]>.5*a[0]: r.append(sr/k)
    return np.median(r) if r else 0
if __name__=='__main__':
    v,sr=sf.read(S+'/vo16.wav',dtype='float32'); ref=emb(v,sr); a=emb(v[:sr*12],sr); b=emb(v[sr*13:],sr); print('self',[float(p@q) for p,q in zip(a,b)],'f0',f0(v,sr))
    t=kok() if part=='k' else vck(); ids=(list(range(0,11))+list(range(20,24))+[28,30,31,32]) if part=='k' else range(int(sys.argv[3]),int(sys.argv[4])); R=[]
    for i in ids:
        g=t.generate('This Saturday, the twenty sixth of December. See you at eleven thirty A M.',sid=i,speed=1.0); x=np.array(g.samples,np.float32); x/=abs(x).max(); e=emb(x,g.sample_rate); R.append((round(float(sum(p@q for p,q in zip(e,ref))/2),3),i,round(f0(x,g.sample_rate)),round(len(x)/g.sample_rate,2)))
    print(part,sorted(R)[::-1][:7])
