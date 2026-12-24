import sherpa_onnx as so,numpy as np,soundfile as sf,sys,json
from scipy.signal import resample_poly
S=sys.argv[1]; V='vo'+sys.argv[2]; import os; os.makedirs(S+'/r2/'+V,exist_ok=True); d=S+'/tts/kokoro-multi-lang-v1_0/'
t=so.OfflineTts(so.OfflineTtsConfig(model=so.OfflineTtsModelConfig(kokoro=so.OfflineTtsKokoroModelConfig(model=d+'model.onnx',voices=d+'voices.bin',tokens=d+'tokens.txt',data_dir=d+'espeak-ng-data',dict_dir=d+'dict',lexicon=d+'lexicon-gb-en.txt,'+d+'lexicon-zh.txt'),num_threads=2)))
L=dict(a1=('This is Strawberry.',.95),a2=('Sweet. Adorable.',.9),a3=('And extremely aware of it.',1.0),
b1=('This, is Chocolate.',.92),b2=('Dark. Mysterious.',.85),b3=('Basically, a square.',.95),
c1=('Nobody blinked.',.95),c2=('Mostly, because they have no eyes.',1.08),
d1=('Strawberry goes for the win!',1.1),d2=('Oh! Blocked!',1.05),d3=('Third umpire!',1.05),d4=('Too cute to call.',1.0),
e1=('Make your own, and settle it yourself.',1.05),f1=('Team Strawberry, or Team Chocolate?',1.05),f2=('This Saturday, eleven thirty A M.',1.1))
o={}
for k,(x,sp) in L.items():
    g=t.generate(x,sid=int(sys.argv[2]),speed=sp); y=resample_poly(np.array(g.samples,np.float32),2,1); a=np.where(abs(y)>.015*abs(y).max())[0]; y=y[max(0,a[0]-300):a[-1]+1500]; y/=np.sqrt((y[abs(y)>.05*abs(y).max()]**2).mean())/.16; y=np.tanh(y); sf.write(S+'/r2/'+V+'/'+k+'.wav',y,48000); o[k]=round(len(y)/48000,2)
print(json.dumps(o)); json.dump(o,open(S+'/r2/'+V+'/len.json','w'))
