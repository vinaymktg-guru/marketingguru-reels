import numpy as np
from PIL import Image
from scipy import ndimage as nd
from rembg import remove, new_session
s=new_session('isnet-general-use')
for n in range(1,6):
    im=Image.open(f'r{n}.jpg').convert('RGB')
    o=remove(im,session=s); a=np.array(o)
    al=a[...,3]; al[al<110]=0
    lab,k=nd.label(al>0); sz=nd.sum(al>0,lab,range(1,k+1)); keep=lab==(np.argmax(sz)+1)
    a[...,3]=np.where(keep,al,0)
    ys,xs=np.where(a[...,3]>0); a=a[ys.min():ys.max()+1,xs.min():xs.max()+1]
    Image.fromarray(a).save(f'cut_{n}.png'); print(n,a.shape)
