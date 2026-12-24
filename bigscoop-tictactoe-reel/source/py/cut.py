import sys,cv2,numpy as np,onnxruntime as ort
s=ort.InferenceSession('dl/isnet.onnx',providers=['CPUExecutionProvider'])
def matte(im):
    h,w=im.shape[:2]; x=cv2.resize(im[:,:,::-1],(1024,1024)).astype(np.float32); x=(x/255-.5)[None].transpose(0,3,1,2)
    y=s.run(None,{s.get_inputs()[0].name:x.astype(np.float32)})[0][0,0]; y=(y-y.min())/(y.max()-y.min()); return cv2.resize(y,(w,h),interpolation=cv2.INTER_CUBIC).clip(0,1)
