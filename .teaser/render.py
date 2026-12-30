from PIL import Image,ImageDraw,ImageFont,ImageOps,ImageFilter
import numpy as np,subprocess as sp,glob,math,wave
ff='C:/Program Files/PictoBlox/resources/ffmpeg/win/ffmpeg.exe'
V=sorted(glob.glob('WhatsApp*.mp4'))
W,H=720,1280
S=(W,H)
def call(*args):return [ff,'-v','error','-y',*map(str,args)]
rate=48000
a=np.zeros(rate*24)
rng=np.random.default_rng(7)
def add(t,x):a[int(t*rate):int(t*rate)+len(x)]+=x
for i,t in enumerate([0,4,8,12,16]):
 x=np.frombuffer(sp.check_output(call('-ss',5,'-i',V[i%4],'-t',4,'-af','highpass=f=280,lowpass=f=3700','-ar',rate,'-ac',1,'-f','f32le','-')),np.float32)
 add(t,x/(max(abs(x))+.001)*.14*np.minimum(1,np.sin(np.linspace(0,np.pi,len(x)))*6))
for t in [0,2,5,8,11,14,17,18,19,20]:
 x=np.arange(rate*2)/rate
 add(t,(.65 if t in [0,8,20] else .36)*np.exp(-x*4)*np.sin(6.283*(46*x+6*(1-np.exp(-x*24)))))
 if t:
  x=np.arange(24000)/rate
  add(t-.39,np.convolve(rng.normal(size=len(x)),np.ones(14)/14,'same')*.47*np.exp(-abs(x-.39)*14))
with wave.open('.teaser/mix.wav','wb') as f:
 f.setparams((1,2,rate,0,'NONE','NONE'));f.writeframes((np.tanh(a)*32000).astype('<i2').tobytes())
enc=sp.Popen(call('-f','rawvideo','-pix_fmt','rgb24','-s','720x1280','-r',24,'-i','-','-i','.teaser/mix.wav','-c:v','libx264','-threads',4,'-preset','veryfast','-crf',16,'-pix_fmt','yuv420p','-c:a','aac','-b:a','160k','-movflags','+faststart','Sesame - Part 01.mp4'),stdin=sp.PIPE)
red='#ff442c'
white='#fff6e9'
def font(n,b=False):return ImageFont.truetype('C:/Windows/Fonts/'+('ariblk' if b else 'consolab')+'.ttf',n)
y,x=np.mgrid[:H,:W]
mask=Image.fromarray(np.uint8(255*np.clip(.12+.3*((x-360)/360)**2+.72*np.clip((y-590)/420,0,1)+.45*np.clip((320-y)/320,0,1),0,.94)))
dark=Image.new('RGB',S,(6,10,15))
photos=[ImageOps.exif_transpose(Image.open(p)).convert('RGB') for p in ['wiring mess.jpeg','simulation.png','wiring diagram.png']]
photos[1]=photos[1].crop((418,28,640,260))
photos[2]=ImageOps.invert(photos[2].crop((95,64,458,435)))
shots=[(0,2,2,5.3,'01   /   THE BUILD','IT STARTS','IN RED.'),(2,5,1,.1,'02   /   FILAMENT','ONE','SPOOL.'),(5,8,3,9,'03   /   PRINTING','LAYER BY','LAYER.'),(8,11,-3,0,'04   /   CIRCUITRY','ONE TINY','BRAIN.'),(11,14,-1,0,'05   /   WIRING','EIGHT','SERVOS.'),(14,17,-2,0,'06   /   SIMULATION','MOVEMENT','IN CODE.'),(17,18,0,10,'','',''),(18,19,-1,0,'','',''),(19,20,2,6,'','',''),(20,24,None,0,'PROJECT','SESAME','')]
sheet=Image.new('RGB',(6*135,4*240))
for start,end,k,ss,tag,l1,l2 in shots:
 N=(end-start)*24
 if k!=None and k>=0:
  p=sp.Popen(call('-ss',ss,'-i',V[k],'-vf','fps=24,scale=720:1280,eq=contrast=1.16:saturation=1.2:brightness=-0.055','-frames:v',N,'-f','rawvideo','-pix_fmt','rgb24','-'),stdout=sp.PIPE)
 for j in range(N):
  u=j/N;t=start+j/24
  if k==None:im=dark.copy()
  else:
   if k>=0:
    buf=p.stdout.read(W*H*3)
    if buf:base=Image.frombytes('RGB',S,buf)
   else:base=photos[-k-1]
   w,h=base.size
   z=1.02+.11*u+.12*max(0,1-j/6)**2+.13*max(0,1-(N-j)/5)**2
   if k==-1:z+=.65 if start==11 else 1.35
   cw=min(w,h*W/H)/z;ch=cw*H/W
   a=(w-cw)*(.5 if k>=0 else .28+.45*u);b=(h-ch)*(.29 if k==-1 else .5)
   im=base.resize(S,Image.Resampling.BILINEAR,box=(a,b,a+cw,b+ch))
   im=Image.composite(dark,im,mask)
   if j<3 and start:im=Image.blend(im,Image.new('RGB',S,'#ff481f'),.37*(1-j/3))
  d=ImageDraw.Draw(im)
  if k==None:
   for i in range(42):
    r=12+i*13+u*25
    d.ellipse((360-r,611-r,360+r,611+r),outline=(int(60-i*.93),17,19))
   d.text((360,460),'P R O J E C T',font=font(28),anchor='mm',fill=red)
   d.text((360,586),'SESAME',font=font(127,1),anchor='mm',fill=white)
   if j>=12:d.text((360,741),'MEET MY LITTLE PARTNER',font=font(31),anchor='mm',fill=white)
   if j>=22:d.text((360,798),'IN PART 02',font=font(37),anchor='mm',fill=red)
   d.text((360,1080),'Z A I N   R A S H I D',font=font(21),anchor='mm',fill=white)
   im=Image.blend(dark,im,min(1,(N-j)/12))
  else:
   d.rectangle((55,114,68,127),fill=red)
   d.text((84,108),'ZAIN RASHID    /    BUILD LOG',font=font(22),fill=white)
   d.text((660,108),'01',anchor='ra',font=font(22),fill=white)
   if tag:
    d.text((55,807),tag,font=font(27),fill=white)
    for i,line in enumerate([l1,l2]):
     v=min(1,max(0,(j+2-i*4)/8))
     size=min(105,int(60800/font(100,1).getlength(line)))
     if v:d.text((50,855+102*i+int(46*(1-v)**3)),line,font=font(size,1),anchor='lt',fill=white if not i else red)
   d.rectangle((55,1110,665,1112),fill='#504949');d.rectangle((55,1110,55+int(t*30.5),1113),fill=red)
  if j%24==13:sheet.paste(im.resize((135,240)),(int(t)%6*135,int(t)//6*240))
  enc.stdin.write(im.tobytes())
 if k!=None and k>=0:p.wait()
enc.stdin.close();print(enc.wait());sheet.save('.teaser/review.jpg',quality=94)
