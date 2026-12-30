from PIL import Image,ImageDraw,ImageFont,ImageOps,ImageFilter
import numpy as np,subprocess as sp,glob,math,wave
ff='C:/Program Files/PictoBlox/resources/ffmpeg/win/ffmpeg.exe'
V=sorted(glob.glob('WhatsApp*.mp4'))
W,H=720,1280
S=(W,H)
def call(*args):return [ff,'-v','error','-y',*map(str,args)]

V=['crab wave.mp4','crab robot seasme by zain.mp4']
music=glob.glob('.teaser/*b6bc8c108ba4.wav')[0]
sp.run(call('-i',music,'-filter_complex','[0:a]asplit[a][b];[a]atrim=end=12[a1];[b]atrim=start=7.97,asetpts=PTS-STARTPTS[b1];[a1][b1]acrossfade=d=0.03,atrim=end=24,afade=t=out:st=22:d=2,alimiter=limit=0.92:level=0','.teaser/score.wav'),check=True)
enc=sp.Popen(call('-f','rawvideo','-pix_fmt','rgb24','-s','720x1280','-r',24,'-i','-','-i','.teaser/score.wav','-c:v','libx264','-threads',4,'-preset','veryfast','-crf',16,'-pix_fmt','yuv420p','-c:a','aac','-b:a','160k','-movflags','+faststart','Sesame - Part 02.mp4'),stdin=sp.PIPE)
red='#ff442c'
white='#fff6e9'
def font(n,b=False):return ImageFont.truetype('C:/Windows/Fonts/'+('ariblk' if b else 'consolab')+'.ttf',n)
y,x=np.mgrid[:H,:W]
mask=Image.fromarray(np.uint8(255*np.clip(.12+.3*((x-360)/360)**2+.72*np.clip((y-590)/420,0,1)+.45*np.clip((320-y)/320,0,1),0,.94)))
dark=Image.new('RGB',S,(6,10,15))

photos=[ImageOps.exif_transpose(Image.open(p)).convert('RGB') for p in ['seasme looking.jpeg','Seasme-pet companion.jpeg','simulation.png','wiring mess.jpeg']]
photos[2]=photos[2].crop((0,20,410,296))
shots=[(0,4,0,0,'01   /   FIRST CONTACT','HE SAYS','HELLO.'),(4,6,-1,0,'02   /   THE REVEAL','MEET','SESAME.'),(6,8,-3,0,'03   /   SIMULATION','FROM','PIXELS.'),(8,10,-4,0,'04   /   ASSEMBLY','TO EIGHT','SERVOS.'),(10,12,-2,0,'05   /   ON BOARD','ESP32-S2','INSIDE.'),(12,14,0,7.24,'06   /   WI-FI','ONE TAP.',''),(14,16,0,4.1,'07   /   MOTION','FOUR LEGS.',''),(16,19.5,1,0,'08   /   OLED','SO MUCH','ATTITUDE.'),(19.5,24,-1,0,'','','')]
sheet=Image.new('RGB',(6*135,4*240))
for start,end,k,ss,tag,l1,l2 in shots:
 N=int((end-start)*24)
 if k!=None and k>=0:
  p=sp.Popen(call('-ss',ss,'-i',V[k],'-vf',f'setpts={1.21 if k==1 else 1}*PTS,fps=24,scale=720:1280,eq=contrast=1.16:saturation=1.2:brightness=-0.055','-frames:v',N,'-f','rawvideo','-pix_fmt','rgb24','-'),stdout=sp.PIPE)
 for j in range(N):
  u=j/N;t=start+j/24
  if k==None:im=dark.copy()
  else:
   if k>=0:
    buf=p.stdout.read(W*H*3)
    if buf:base=Image.frombytes('RGB',S,buf)
   else:base=photos[-k-1]
   w,h=base.size

   z={-1:1.04,-2:1.09,-3:1.03,-4:1.23,0:1.38 if start!=12 else 1.02,1:1.49}[k]+.11*u+.16*max(0,1-j/7)**2+.13*max(0,1-(N-j)/5)**2
   if start==19.5:z=1.24-.22*(1-(1-u)**4)
   cw=min(w,h*W/H)/z;ch=cw*H/W
   a=(w-cw)*(.42+.14*u if k<0 else .5)
   b=(h-ch)*({-1:.94,-2:.52,-3:.5,-4:.32,0:.54,1:.25}[k])
   if k==-3:
    im=base.resize(S).filter(ImageFilter.GaussianBlur(40))
    wid=int(690+60*u);pic=base.resize((wid,int(wid*h/w)))
    im.paste(pic,((720-wid)//2,304))
   else:im=base.resize(S,Image.Resampling.BILINEAR,box=(a,b,a+cw,b+ch))
   im=Image.composite(dark,im,mask)
   if j<4 and start:im=Image.blend(im,Image.new('RGB',S,'#ff5228' if start!=19.5 else '#fffce8'),.52*(1-j/4)**2)
  d=ImageDraw.Draw(im)
  if start==19.5:
   d.text((360,184),'P R O J E C T',font=font(29),anchor='mm',fill=white)
   d.text((360,282),'SESAME',font=font(128,1),anchor='mm',fill=white,stroke_width=2,stroke_fill='#211517')
   d.rectangle((288,367,432,373),fill=red)
   d.text((360,970),'BUILT BY ZAIN RASHID',font=font(36),anchor='mm',fill=white)
   if j>15:d.text((360,1045),'GITHUB LINK IN POST',font=font(27),anchor='mm',fill=white)
   im=Image.blend(dark,im,min(1,(N-j)/14))
  else:
   d.rectangle((55,114,68,127),fill=red)
   d.text((84,108),'ZAIN RASHID    /    ROBOTICS',font=font(22),fill=white)
   d.text((660,108),'02',anchor='ra',font=font(22),fill=white)
   if tag:
    d.text((55,807),tag,font=font(27),fill=white)
    for i,line in enumerate([l1,l2]):
     v=min(1,max(0,(j+2-i*4)/8))
     if not line:continue
     size=min(105,int(60800/font(100,1).getlength(line)))
     if v:d.text((50,855+102*i+int(46*(1-v)**3)),line,font=font(size,1),anchor='lt',fill=white if not i else red)
   d.rectangle((55,1110,665,1112),fill='#504949');d.rectangle((55,1110,55+int(t*31.25),1113),fill=red)
  if (j+int(start*24))%24==13:sheet.paste(im.resize((135,240)),(int(t)%6*135,int(t)//6*240))
  enc.stdin.write(im.tobytes())
 if k!=None and k>=0:p.wait()
enc.stdin.close();print(enc.wait());sheet.save('.teaser/review2.jpg',quality=94)
