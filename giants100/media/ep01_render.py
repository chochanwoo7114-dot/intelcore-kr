from PIL import Image, ImageDraw, ImageFont, ImageFilter
import subprocess, os
W,H=1080,1920
FB='/usr/share/fonts/opentype/noto/NotoSansCJK-Black.ttc'; FBo='/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc'; FR='/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc'
SER='/usr/share/fonts/opentype/noto/NotoSerifCJK-Bold.ttc'
if not os.path.exists(SER): SER=FB
GOLD=(201,162,75); INK=(20,17,10); CREAM=(245,233,200)
def f(p,s): return ImageFont.truetype(p,s)
def wrap(d,t,font,maxw):
    out=[];line=''
    for ch in t:
        if ch=='\n': out.append(line); line=''; continue
        if d.textlength(line+ch,font=font)>maxw and line: out.append(line); line=ch
        else: line+=ch
    if line: out.append(line)
    return out
def base(top='주식 거인 열전 · 1화'):
    im=Image.new('RGB',(W,H),INK); d=ImageDraw.Draw(im)
    for i in range(0,H,6): d.line([(0,i),(W,i)],fill=(24+i//160,20+i//200,12))
    d.rectangle([0,0,W,14],fill=GOLD)
    d.text((70,90),top,font=f(FBo,38),fill=GOLD)
    d.text((70,H-120),'정보·교육 목적 · 매매 권유 아님 · intelcore.kr',font=f(FR,28),fill=(170,155,120))
    return im,d
def center(d,lines,font,y,fill,gap=1.35):
    for i,l in enumerate(lines):
        w=d.textlength(l,font=font); d.text(((W-w)/2,y+i*font.size*gap),l,font=font,fill=fill)
S=[]
# 1 hook
im,d=base(); center(d,wrap(d,'벤저민 그레이엄이라면',f(SER,76),900),f(SER,76),620,CREAM); center(d,wrap(d,'사기 전에\n무엇부터 볼까?',f(FB,104),940),f(FB,104),800,GOLD); S.append((im,4.5))
# 2 who
im,d=base(); center(d,['BENJAMIN GRAHAM'],f(FBo,44),560,GOLD); center(d,['벤저민 그레이엄'],f(SER,96),640,CREAM); center(d,['1894 – 1976'],f(FBo,52),800,(200,185,150)); center(d,wrap(d,'"가치투자의 아버지"로 불리는 미국의 투자자·교수',f(FBo,46),900),f(FBo,46),960,CREAM); center(d,['인물 사진 대신 이름으로 소개합니다'],f(FR,30),1200,(150,140,110)); S.append((im,6.5))
# 3 maxim
im,d=base(); center(d,['GIP 원칙 (자체 집필)'],f(FBo,40),560,GOLD); center(d,wrap(d,'값을 매기기 전에 사지 말고,\n안전마진 없이 사지 않는다.',f(SER,78),940),f(SER,78),680,CREAM); center(d,['※ 실제 어록 인용이 아니라 철학을 요약한 GIP 문장'],f(FR,30),1060,(150,140,110)); S.append((im,7))
# 4 PBR
im,d=base(); center(d,['오늘의 증권 스킬 ①'],f(FBo,42),430,GOLD); center(d,['PBR'],f(FB,170),510,CREAM); center(d,['주가 ÷ 주당순자산'],f(FB,70),730,GOLD)
d.rounded_rectangle([110,880,970,1300],30,fill=(34,29,18),outline=GOLD,width=3)
for i,(a,b) in enumerate([('주가','8,000원'),('주당순자산','10,000원'),('PBR','0.8배')]):
    d.text((170,930+i*115),a,font=f(FBo,54),fill=CREAM); w=d.textlength(b,font=f(FB,60)); d.text((910-w,925+i*115),b,font=f(FB,60),fill=GOLD if i==2 else CREAM)
center(d,['장부가보다 20% 싸게 거래되는 셈 (가상 예시)'],f(FBo,38),1350,(200,185,150)); S.append((im,10))
# 5 margin
im,d=base(); center(d,['오늘의 증권 스킬 ②'],f(FBo,42),430,GOLD); center(d,['안전마진'],f(FB,140),510,CREAM)
d.rounded_rectangle([110,760,970,1250],30,fill=(34,29,18),outline=GOLD,width=3)
for i,(a,b) in enumerate([('내가 매긴 가치','12,000원'),('지금 주가','8,000원'),('안전마진','약 33%')]):
    d.text((170,810+i*130),a,font=f(FBo,54),fill=CREAM); w=d.textlength(b,font=f(FB,62)); d.text((910-w,805+i*130),b,font=f(FB,62),fill=GOLD if i==2 else CREAM)
center(d,wrap(d,'(12,000 − 8,000) ÷ 12,000 — 틀려도 버틸 여유',f(FBo,40),900),f(FBo,40),1300,(200,185,150)); center(d,['숫자는 이해를 돕는 가상 예시입니다'],f(FR,30),1420,(150,140,110)); S.append((im,10))
# 6 limits
im,d=base(); center(d,['⚠ 한계도 함께'],f(FB,80),520,GOLD)
for i,t in enumerate(['브랜드·기술 같은 무형자산은\n장부에 잘 안 보인다','PBR이 낮은 데는\n구조적 이유가 있을 수 있다']):
    d.rounded_rectangle([110,700+i*330,970,960+i*330],26,fill=(34,29,18)); center(d,wrap(d,t,f(FBo,54),780),f(FBo,54),740+i*330,CREAM)
S.append((im,8))
# 7 note
im,d=base(); center(d,['오늘 노트에 한 줄'],f(FB,78),560,GOLD); d.rounded_rectangle([110,720,970,1100],26,fill=CREAM); center(d,wrap(d,'□ 사기 전에\n내재가치를 먼저\n숫자로 적어 본다',f(FB,66),760),f(FB,66),760,INK); S.append((im,7))
# 8 end
im,d=base(); center(d,['주식 거인 열전'],f(SER,96),600,CREAM); center(d,['다음 화: 버핏의 해자 — ROE'],f(FBo,52),780,GOLD); center(d,wrap(d,'100인 금융 위인 프로젝트\nintelcore.kr/giants100',f(FBo,50),900),f(FBo,50),960,CREAM); center(d,['더 자세한 기사는 thedailymoney.com에서 확인'],f(FBo,36),1200,(200,185,150)); S.append((im,5))
os.makedirs('f',exist_ok=True); args=[]; filt=[]; t=0
for i,(im,dur) in enumerate(S):
    p=f'f/s{i}.png'; im.save(p); args+=['-loop','1','-framerate','30','-t',str(dur+0.6),'-i',p]
n=len(S); fc=''; prev='0:v'; off=0
for i in range(n): fc+=f'[{i}:v]scale=1080:1920,setsar=1,format=yuv420p[v{i}];'
cur='v0'; off=S[0][1]
for i in range(1,n):
    fc+=f'[{cur}][v{i}]xfade=transition=fade:duration=0.6:offset={off:.2f}[x{i}];'; cur=f'x{i}'; off+=S[i][1]
total=off+0.6
fc+=f"aevalsrc='0.05*sin(2*PI*220*t)*(0.6+0.4*sin(2*PI*0.25*t))+0.04*sin(2*PI*277.18*t)+0.035*sin(2*PI*329.63*t)':s=44100:d={total:.2f},afade=t=in:d=1,afade=t=out:st={total-1.5:.2f}:d=1.5[a]"
cmd=['ffmpeg','-y','-loglevel','error']+args+['-filter_complex',fc,'-map',f'[{cur}]','-map','[a]','-t',f'{total:.2f}','-c:v','libx264','-preset','veryfast','-crf','21','-pix_fmt','yuv420p','-c:a','aac','-b:a','96k','-movflags','+faststart','ep01.mp4']
subprocess.run(cmd,check=True); print('total',total)
# thumbnail (first)
th=Image.new('RGB',(1280,720),INK); d=ImageDraw.Draw(th)
d.rectangle([0,0,1280,12],fill=GOLD); d.text((60,70),'주식 거인 열전 1화',font=f(FBo,40),fill=GOLD)
d.text((60,150),'그레이엄은',font=f(FB,96),fill=CREAM); d.text((60,270),'이 숫자부터 봤다',font=f(FB,110),fill=GOLD)
d.rounded_rectangle([60,450,600,640],24,fill=GOLD); d.text((95,470),'PBR',font=f(FB,130),fill=INK)
d.text((640,470),'안전마진 계산',font=f(FB,62),fill=CREAM); d.text((640,560),'5분이면 끝',font=f(FBo,52),fill=(200,185,150))
th.save('ep01-thumb.jpg',quality=90)
