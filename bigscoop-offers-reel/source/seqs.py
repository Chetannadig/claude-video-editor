# smooth 15fps 3D renders to 30fps with motion-compensated in-between frames, at full size
import subprocess,sys,glob,os
for k,o in(('pizza2','pizza'),('split','split')):
    if len(sys.argv)>1 and k not in sys.argv[1:]: continue
    d=f'web/seq/{o}'; os.makedirs(d,exist_ok=True)
    fs=sorted(glob.glob(f'3d/{k}/*.jpg')); open(f'{k}.txt','w').write(''.join(f"file '{os.path.abspath(f)}'\nduration 0.0666667\n" for f in fs+[fs[-1]]))
    subprocess.run(['ffmpeg','-y','-v','error','-f','concat','-safe','0','-i',f'{k}.txt','-vf','fps=15,minterpolate=fps=30:mi_mode=mci:mc_mode=aobmc:me_mode=bidir:vsbmc=1,scale=1080:1920:flags=lanczos,unsharp=5:5:.5','-start_number','0','-q:v','3',d+'/%03d.jpg'],check=True); print(k,len(os.listdir(d)))
