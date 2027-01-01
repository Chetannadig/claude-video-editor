# voiceover: lines -> wav files + lengths; also writes a transcript check
import numpy as np,soundfile as sf,json,sys,os
from scipy.signal import resample_poly,butter,sosfilt
from kokoro_onnx import Kokoro
k=Kokoro('tts/kokoro-v1.0.onnx','tts/voices-v1.0.bin')
mix={'A':dict(af_heart=.6,hf_alpha=.4),'B':dict(hf_alpha=.55,bf_emma=.45),'C':dict(af_heart=.45,hf_beta=.55)}
L=[('hook','Warning! Do not watch this hungry.',1.02,'en-us'),
('intro','Big Scoop Café. Five offers. Which one are you craving?',1.08,'en-us'),
('o499','Want it all? Treat Treasure! Drink, fries, a main, and dessert. All at four ninety nine.',1.1,'en-us'),
('o399','Properly hungry? Happy Meal! A shake, fries, and that burger. Three ninety nine.',1.1,'en-us'),
('o399b','Properly hungry? Happy Combo! A shake, fries, and that burger. Three ninety nine.',1.1,'en-us'),
('o299','Cold evening? Quick Treat! Hot sip, crispy bite. Two ninety nine.',1.06,'en-us'),
('o199','Got a friend? Dual Deal! One milk boba, one fizz. One ninety nine.',1.08,'en-us'),
('o79','Only thirsty? Solo Sips. Ice cold, seventy nine!',1.04,'en-us'),
('end','So, what are you craving? Come in today. Big Scoop Café, Shivamogga.',1.0,'en-us')]
V=sys.argv[1]; d=f'vo/{V}'; os.makedirs(d,exist_ok=True)
st=sum(k.get_voice_style(n)*w for n,w in mix[V].items()); o={}
for key,tx,sp,lg in L:
    ph=k.tokenizer.phonemize(tx,lg)
    if key=='end': ph=ph.split('kæfˈeɪ')[0]+'kæfˈeɪ, ʃɪʋəmˈɒɡɡɑː.' if 'kæfˈeɪ' in ph else ph
    x,sr=k.create(ph,voice=st,speed=sp,is_phonemes=True)
    y=resample_poly(x.astype(np.float32),2,1); a=np.where(abs(y)>.015*abs(y).max())[0]; y=y[max(0,a[0]-400):a[-1]+2400]
    y=sosfilt(butter(2,80,'high',fs=48000,output='sos'),y); y/=np.sqrt((y[abs(y)>.05*abs(y).max()]**2).mean())/.16; y=np.tanh(y)
    sf.write(f'{d}/{key}.wav',y,48000); o[key]=round(len(y)/48000,2)
json.dump(o,open(d+'/len.json','w')); print(V,o,round(sum(v for q,v in o.items() if q!='o399b'),1)); print(ph)
import sherpa_onnx as so
m='tts/sherpa-onnx-whisper-base.en/base.en-'; R=so.OfflineRecognizer.from_whisper(encoder=m+'encoder.int8.onnx',decoder=m+'decoder.int8.onnx',tokens=m+'tokens.txt',num_threads=1)
for key,*_ in L:
    x,sr=sf.read(f'{d}/{key}.wav',dtype='float32'); s=R.create_stream(); s.accept_waveform(sr,x); R.decode_stream(s); print(' ',key,'|',s.result.text.strip())
