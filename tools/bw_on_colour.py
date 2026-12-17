"""Person in B&W, background in vivid colour, sharpened.
Usage: python3 bw_on_colour.py <post_dir> x0 y0 width   (crop in photo pixels, 4:5)"""
import sys, os, numpy as np
from PIL import Image, ImageFilter, ImageEnhance, ImageOps
from scipy import ndimage as nd
d,x0,y0,w=sys.argv[1],*map(int,sys.argv[2:5])
im=Image.open(os.path.join(d,'photo.jpg')).convert('RGB')
mp=os.path.join(d,'mask.png')
if os.path.exists(mp): soft=np.array(Image.open(mp))/255.
else:
    from rembg import remove,new_session
    ms=[np.array(remove(im,session=new_session(m),only_mask=True))/255. for m in ['isnet-general-use','u2net_human_seg']]
    bm=np.maximum(*ms)>0.4
    bm=nd.binary_closing(bm,iterations=25); bm=nd.binary_fill_holes(bm)
    lab,n=nd.label(bm); s=nd.sum(bm,lab,range(1,n+1)); bm=lab==(np.argmax(s)+1)
    m=Image.fromarray((bm*255).astype('uint8')).filter(ImageFilter.GaussianBlur(3)); m.save(mp)
    soft=np.array(m)/255.
sharp=im.filter(ImageFilter.UnsharpMask(radius=2.2,percent=140,threshold=2))
g=ImageEnhance.Contrast(ImageOps.grayscale(sharp)).enhance(1.3).convert('RGB')
col=ImageEnhance.Color(sharp).enhance(1.7)
col=ImageEnhance.Contrast(col).enhance(1.12)
col=ImageEnhance.Brightness(col).enhance(1.06)
o=Image.fromarray((np.array(g)*soft[...,None]+np.array(col)*(1-soft[...,None])).astype('uint8'))
h=int(w*1.25)
o=o.crop((x0,y0,x0+w,y0+h)).resize((1080,1350),Image.LANCZOS).filter(ImageFilter.UnsharpMask(radius=1.2,percent=80,threshold=1))
o.save(os.path.join(d,'bw_color_close.jpg'),quality=96)
