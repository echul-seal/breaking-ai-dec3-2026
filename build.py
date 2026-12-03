import subprocess
from PIL import Image, ImageDraw, ImageFont
W,H=1280,720
segs=[
 ('p01','s1','BREAKING ON TECH / AI X','Thursday, Dec 3, 2026'),
 ('p02','s1','NSA','Move to post-quantum crypto, now'),
 ('p03','s1','THE REACTION','@elonmusk  \u00b7  @eastdakota  \u00b7  BTC under $53K (@KobeissiLetter)'),
 ('p04','s1','THE PUSHBACK','NSA: not an "immediate and widespread threat"  (@kaepora)'),
 ('p05','s2','ANTHROPIC','Claude: counterexample to the invariant subspace problem (not peer reviewed)'),
 ('p06','s3','@SenSanders','"AI is a national emergency"'),
 ('p07','s4','OPENAI x SPACEX','New deal: OpenAI models stay in Grok Build'),
 ('p08','s2','',"That's the day."),
]
def ov(i,k,t):
  im=Image.new('RGBA',(W,H),(0,0,0,0)); d=ImageDraw.Draw(im)
  for y in range(H-230,H):
    a=int(200*(y-(H-230))/230); d.line([(0,y),(W,y)],fill=(0,0,0,a))
  fk=ImageFont.load_default(size=22); ft=ImageFont.load_default(size=38)
  words=t.split(); lines=[]; cur=''
  for w in words:
    s=(cur+' '+w).strip()
    if d.textlength(s,font=ft)>W-140: lines.append(cur); cur=w
    else: cur=s
  lines.append(cur)
  y=H-60-len(lines)*48
  if k:
    d.rectangle([60,y-44,60+d.textlength(k,font=fk)+24,y-10],fill=(255,59,48,235)); d.text((72,y-40),k,font=fk,fill='white')
  for l in lines:
    d.text((60,y),l,font=ft,fill='white'); y+=48
  im.save(f'ov{i}.png')
outs=[]
for i,(p,s,k,t) in enumerate(segs):
  ov(i,k,t)
  dur=float(subprocess.check_output(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',p+'.mp3']).decode())+0.5
  n=int(dur*25)+1
  z = "'min(1.0+0.08*on/%d,1.08)'"%n if i%2==0 else "'max(1.08-0.08*on/%d,1.0)'"%n
  f=f"[0:v]scale=2560:-2,zoompan=z={z}:x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d={n}:s={W}x{H}:fps=25,format=yuv420p[bg];[bg][1:v]overlay=0:0,fade=t=in:st=0:d=0.3,fade=t=out:st={dur-0.3:.2f}:d=0.3[v];[2:a]apad=pad_dur=0.5[a]"
  o=f'seg{i}.mp4'
  subprocess.run(['ffmpeg','-y','-loglevel','error','-loop','1','-i',s+'.png','-i',f'ov{i}.png','-i',p+'.mp3','-filter_complex',f,'-map','[v]','-map','[a]','-t',f'{dur:.2f}','-c:v','libx264','-preset','veryfast','-crf','20','-c:a','aac','-ar','44100','-ac','2',o],check=True)
  outs.append(o)
open('list.txt','w').write(''.join(f"file '{o}'\n" for o in outs))
subprocess.run(['ffmpeg','-y','-loglevel','error','-f','concat','-safe','0','-i','list.txt','-c','copy','-movflags','+faststart','final.mp4'],check=True)
