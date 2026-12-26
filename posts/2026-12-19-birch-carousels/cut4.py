import numpy as np
from PIL import Image, ImageFilter
from scipy import ndimage as nd
from rembg import remove, new_session
im=Image.open('r4.jpg').convert('RGB')
ms=[np.array(remove(im,session=new_session(m),only_mask=True))/255. for m in ['isnet-general-use','u2net_human_seg']]
bm=np.maximum(*ms)>0.35
bm=nd.binary_closing(bm,iterations=12); bm=nd.binary_fill_holes(bm)
lab,n=nd.label(bm); s=nd.sum(bm,lab,range(1,n+1)); bm=lab==(np.argmax(s)+1)
m=Image.fromarray((bm*255).astype('uint8')).filter(ImageFilter.GaussianBlur(1.5))
a=np.array(im.convert('RGBA')); a[...,3]=np.array(m)
ys,xs=np.where(a[...,3]>0); a=a[ys.min():ys.max()+1,xs.min():xs.max()+1]
Image.fromarray(a).save('cut_4.png'); print(a.shape)
bg=Image.new('RGB',(a.shape[1],a.shape[0]),(40,120,40)); c=Image.fromarray(a); bg.paste(c,(0,0),c); bg.thumbnail((700,900)); bg.save('/tmp/claude-0/-home-claude-marketingguru-reels/91aadea2-21ed-59ea-b701-d6eb9f68c2be/scratchpad/cut4.jpg')
