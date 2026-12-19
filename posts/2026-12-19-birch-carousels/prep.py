from PIL import Image, ImageFilter
R={1:[(30,850,135,1060),(1370,1095,1575,1195)],
   2:[(80,920,220,1125),(1345,1190,1545,1295)],
   3:[(110,1005,200,1140),(410,1005,510,1140),(1040,1085,1130,1140)],
   4:[],
   5:[(930,440,1560,720)]}
for n,boxes in R.items():
    im=Image.open(f'r{n}.jpg').convert('RGB')
    for b in boxes:
        reg=im.crop(b).filter(ImageFilter.GaussianBlur(22))
        im.paste(reg,b[:2])
    im.save(f'p{n}.jpg',quality=95)
