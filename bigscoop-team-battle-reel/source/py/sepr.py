import sherpa_onnx as so,numpy as np,soundfile as sf,subprocess,time
subprocess.run('ffmpeg -v error -y -i vo3s.wav -ac 2 -ar 44100 v44.wav',shell=True,check=True)
c=so.OfflineSourceSeparationConfig(model=so.OfflineSourceSeparationModelConfig(uvr=so.OfflineSourceSeparationUvrModelConfig(model='sep/u.onnx'),num_threads=4)); s=so.OfflineSourceSeparation(c)
x,sr=sf.read('v44.wav',dtype='float32',always_2d=True); t=time.time(); o=s.process(sample_rate=sr,samples=np.ascontiguousarray(x.T)); print('sec',time.time()-t,len(o.stems))
for i,k in enumerate(('voc','ins')): sf.write(f'sep/{k}.wav',np.array(o.stems[i].data).T,o.sample_rate)
