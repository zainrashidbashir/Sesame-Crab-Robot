from PIL import Image,ImageDraw,ImageFont
import subprocess as sp
ff=r'C:/Program Files/PictoBlox/resources/ffmpeg/win/ffmpeg.exe'
for i,src,start in [(1,'Sesame - Part 01 - Cinematic.mp4',20),(2,'Sesame - Part 02.mp4',19.5)]:
 im=Image.new('RGBA',(720,1280));d=ImageDraw.Draw(im)
 for y in range(825,1280):d.line((0,y,720,y),fill=(6,10,15,min(255,(y-825)*3)))
 def label(y,s,size,color='#fff6e9',face='seguisb'):
  f=ImageFont.truetype('C:/Windows/Fonts/'+face+'.ttf',size)
  d.text((360,y),s,font=f,fill=color,anchor='mm')
 label(894,'A PROJECT BY HIVOTICS',30,face='seguibl')
 label(934,'in collaboration with Skill2Success',27)
 label(994,'B U I L T   B Y',24,'#ff6047','consolab')
 for x in (98,470):d.line((x,994,x+152,994),fill='#a23d32',width=2)
 label(1042,'Zain Rashid   /   Muneeb Javed',34)
 label(1087,'Haseeb   /   Malik',34)
 if i==2:label(1157,'GITHUB LINK IN POST',23,'#d4d6d9','consolab')
 png=f'.teaser/team{i}.png';im.save(png)
 out=f'Sesame - Part 0{i} - Final.mp4'
 sp.run([ff,'-v','error','-y','-i',src,'-loop','1','-framerate','24','-i',png,'-filter_complex',f"[1:v]format=rgba,fade=t=out:st={23.5 if i==1 else 23.416667}:d={.5 if i==1 else .583333}:alpha=1[txt];[0:v][txt]overlay=shortest=1:enable='gte(t,{start})'[v]",'-map','[v]','-map','0:a','-c:a','copy','-c:v','libx264','-threads','4','-preset','veryfast','-crf','14','-movflags','+faststart',out],check=True)
 sp.run([ff,'-v','error','-y','-ss','22','-i',out,'-frames:v','1','-vf','scale=360:640',f'.teaser/end{i}.jpg'],check=True)
 def audio(p):return sp.check_output([ff,'-v','error','-i',p,'-map','0:a','-c','copy','-f','adts','-'])
 assert audio(src)==audio(out)
 print(out, 'identical audio')
