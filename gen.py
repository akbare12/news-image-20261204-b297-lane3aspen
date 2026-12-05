from PIL import Image, ImageDraw, ImageFont
import math, textwrap, os

W=H=1024
img=Image.new('RGB',(W,H),(246,242,231)); d=ImageDraw.Draw(img,'RGBA')
FD='/usr/share/fonts/truetype/dejavu/'
def F(n,s):
    try: return ImageFont.truetype(FD+n,s)
    except: return ImageFont.load_default()
B=lambda s:F('DejaVuSans-Bold.ttf',s); R=lambda s:F('DejaVuSans.ttf',s); S=lambda s:F('DejaVuSerif-Bold.ttf',s)
INK=(24,32,38); PAPER=(246,242,231); DARK=(18,42,44); ASPEN=(151,190,122); ASPEN2=(214,232,178)
RED=(178,48,42); TEAL=(20,105,110); GOLD=(196,138,32); BLUE=(42,82,140); PLUM=(105,58,105)
def rr(box,fill,outline=None,width=1,r=8): d.rounded_rectangle(box,radius=r,fill=fill,outline=outline,width=width)
def txt(x,y,s,f,fill=INK,anchor=None): d.text((x,y),s,font=f,fill=fill,anchor=anchor)
def wrap(s,f,maxw,maxlines=3):
    words=s.split(); lines=[]; cur=''
    for w in words:
        t=(cur+' '+w).strip()
        if d.textlength(t,font=f)<=maxw: cur=t
        else:
            if cur: lines.append(cur)
            cur=w
            if len(lines)>=maxlines: break
    if cur and len(lines)<maxlines: lines.append(cur)
    return lines[:maxlines]
def para(x,y,s,f,maxw,lh,maxlines=3,fill=INK):
    for i,l in enumerate(wrap(s,f,maxw,maxlines)): txt(x,y+i*lh,l,f,fill)
    return y+len(wrap(s,f,maxw,maxlines))*lh
def leaf(cx,cy,sz,ang,col):
    pts=[]
    for t in [i/12*math.pi for i in range(13)]:
        px=math.sin(t)*sz*.42; py=-math.cos(t)*sz
        pts.append((cx+px*math.cos(ang)-py*math.sin(ang),cy+px*math.sin(ang)+py*math.cos(ang)))
    for t in [i/12*math.pi for i in range(12,-1,-1)]:
        px=-math.sin(t)*sz*.42; py=-math.cos(t)*sz
        pts.append((cx+px*math.cos(ang)-py*math.sin(ang),cy+px*math.sin(ang)+py*math.cos(ang)))
    d.polygon(pts,fill=col); d.line([(cx,cy+sz),(cx+math.sin(ang)*sz*.2,cy-sz*.9)],fill=(240,248,220),width=2)

# dark header, masthead top-right with aspen leaves
d.rectangle([0,0,W,112],fill=DARK)
for i,(x,y,s,a) in enumerate([(936,42,30,-.5),(972,34,36,.1),(1002,52,26,.6),(902,58,22,-.9)]): leaf(x,y,s,a,ASPEN if i%2 else ASPEN2)
txt(18,14,'THURSDAY',B(34),(255,255,255)); txt(18,52,'4 DECEMBER 2026',B(30),ASPEN2)
txt(18,88,'41 verified stories  ·  13 lead cards  ·  sources on every item',R(12),(205,225,215))
txt(884,16,'ASPEN DAILY',S(34),(255,255,255),anchor='ra')
txt(884,56,'WORLD FRONT PAGE',B(15),ASPEN2,anchor='ra')
txt(884,80,'One day, checked twice',R(12),(205,225,215),anchor='ra')
# KPI strip on top
d.rectangle([0,112,W,148],fill=(232,238,214)); d.line([(0,148),(W,148)],fill=ASPEN,width=3)
kpis=[('64','Papua+Kendari deaths'),('-6,000','US Nov payroll'),('6.00%','India repo rate'),('$51,100','Bitcoin Friday test'),('8,700t','N. Korea submarine')]
x=16
for v,l in kpis:
    txt(x,117,v,B(19),RED if v in('64','-6,000') else TEAL); txt(x+d.textlength(v,font=B(19))+7,123,l,R(11),INK); x+=204

# left rail: DATE CHECK middle-left
rr([14,160,300,438],(38,40,46),(20,20,24),2,10)
d.rectangle([14,160,300,196],fill=RED); txt(26,167,'DATE CHECK',B(20),(255,255,255)); txt(288,171,'READ FIRST',B(10),(255,220,210),anchor='ra')
checks=[
 ('FRI 4 DEC','Papua toll announced; unrest was mainly 1-2 Dec.'),
 ('THU NIGHT','Sarov blast happened Thu, disclosed Fri.'),
 ('CLAIM','Hormuz: IRGC claims 3 tankers Fri; 1-tanker claim was Thu, similar claim 1 Dec. Unverified.'),
 ('THU','Gaza 22,500 flooded/damaged tents announced Thu; child drowned Wed.'),
 ('THU','Houthi debris injuring 4 in Riyadh was Thu, not Fri.'),
 ('16 OCT','Alleged Burnham-Macron call date; dispute escalated Fri.'),
]
y=205
for tag,s in checks:
    rr([24,y,88,y+17],(84,62,52),None,1,4); txt(29,y+3,tag,B(9),(255,205,170))
    para(94,y-1,s,R(10.5),192,13,3,(242,240,232)); y+=38
txt(24,424,'Friday development ≠ Friday event.',B(10.5),ASPEN2)
# left claim spotlight / aspen panel
rr([14,448,300,684],(27,63,58),None,1,10)
for i,(lx,ly) in enumerate([(258,492),(282,530),(246,548)]): leaf(lx,ly,24,-.6+i*.5,ASPEN)
txt(26,460,'HORMUZ',B(13),ASPEN2); txt(26,480,'CLAIM — NOT\nCONFIRMED',B(25),(255,255,255))
para(26,545,'IRGC says three tankers hit mines overnight and burned: two north of Khasab, one near Musandam. No ship names or casualties given; no independent verification.',R(12),238,16,6,(230,242,230))
rr([26,648,150,672],RED,None,1,5); txt(38,653,'STATUS: CLAIM',B(11),(255,255,255))
txt(288,653,'AP · Arab News',R(10),(205,225,215),anchor='ra')

# hero centre-right
rr([312,160,1010,300],(255,255,255),(180,170,145),2,10)
d.rectangle([312,160,1010,188],fill=RED); txt(326,166,'LEAD 01 · INDONESIA · PAPUA',B(14),(255,255,255)); txt(996,167,'OFFICIAL',B(11),(255,225,210),anchor='ra')
# mini scene: mountains, houses, sun
d.rectangle([326,196,520,288],fill=(214,232,220))
d.ellipse([468,206,506,244],fill=(245,190,70))
d.polygon([(326,288),(390,214),(448,288)],fill=(74,120,88)); d.polygon([(398,288),(466,226),(520,288)],fill=(48,92,72))
for hx in (348,392,438):
    d.rectangle([hx,260,hx+30,286],fill=(250,240,215)); d.polygon([(hx-3,260),(hx+15,245),(hx+33,260)],fill=RED)
txt(536,194,'62 dead in Papua,\n2 in Kendari',B(31),INK)
para(536,260,'Police announced Friday: 69 injured, 11,111 displaced; Wamena 39 deaths. Unrest mainly 1-2 Dec.',R(13),380,16,2)
txt(996,280,'Reuters · AP',B(11),TEAL,anchor='ra')

cards=[
 ('02 RUSSIA · NUCLEAR','5 staff dead at Sarov','Thu-night powder charge exploded at conventional ammo site; fire out, radiation normal, no public threat.','Reuters · AP · OFFICIAL',PLUM),
 ('03 UKRAINE · WAR','Sverdlov plant struck','Kyiv says explosives plant in Dzerzhinsk hit overnight; 53rd GRAU Arsenal also targeted, 2 industrial sites damaged.','Reuters · Ukraine GS · REPORTED',BLUE),
 ('04 GAZA · AID','Camps “disaster zones”','Winter committee urges move to higher ground Fri. 22,500 tents figure was Thu; child drowned Wed.','Anadolu · ANTARA · REPORTED',TEAL),
 ('05 IRAN · HORMUZ','3 tankers claimed mined','IRGC claim Fri: 2 north of Khasab, 1 near Musandam, all burning. Unverified; no names/casualties.','AP · Arab News · CLAIM',RED),
 ('06 RUSSIA · UK/FRANCE','Transcript row escalates','UK envoy Nigel Casey calls Burnham-Macron transcript fake in Moscow; Paris summons senior Russian official.','Reuters · AP · CONFIRMED',PLUM),
 ('07 UNITED STATES · JOBS','Payroll falls 6,000','Nov vs +90,000 expected; jobless 4.1%→4.0% as labour force shrank. Oct revised to +144,000.','Reuters · BLS · OFFICIAL',BLUE),
 ('08 INDIA · RATES','RBI hikes to 6.00%','Repo +50bp from 5.50%, MPC 5-1. Oct retail inflation 6.09%, above 6% cap; calibrated tightening stays.','RBI · Reuters · OFFICIAL',GOLD),
 ('09 MARKETS · CRYPTO','Bitcoin tests $50,000','About $51,100 Fri, lowest since Aug 2024; US spot BTC ETFs lost $715.6m Thu. Snapshot, not close.','CoinDesk · Reuters · TODAY',GOLD),
 ('10 TECH · OPENAI','Revenue flat near $50bn','WSJ: annualised revenue to Nov ~$50bn, flat ~2 months, ~20% below Q4 internal target; Nvidia ~-4% early.','WSJ · Investopedia · REPORTED',TEAL),
 ('11 S. KOREA · COURTS','Yoon: 30→23 years','Seoul appeals court cuts drone-case sentence; Kim Yong-hyun 23 yrs, Yeo In-hyung 10 yrs.','Reuters · Yonhap · CONFIRMED',BLUE),
 ('12 N. KOREA · SUBMARINE','8,700t sub near finish','S. Korean intel: exterior of first nuclear-powered sub in final construction; reactor readiness unclear.','Reuters · Yonhap · REPORTED',PLUM),
 ('13 SAUDI · HOUTHI','Missile intercepted','Saudi air defences stop Houthi missile toward Riyadh Fri, second straight night. 4 hurt by debris Thu.','Al Jazeera · SPA · REPORTED',RED),
]
def icon(cx,cy,kind,col):
    if kind%4==0:
        d.ellipse([cx-13,cy-13,cx+13,cy+13],outline=col,width=3); d.line([(cx,cy),(cx+8,cy-7)],fill=col,width=3)
    elif kind%4==1:
        for i,h in enumerate([8,15,22]): d.rectangle([cx-14+i*10,cy+12-h,cx-7+i*10,cy+12],fill=col)
    elif kind%4==2:
        d.polygon([(cx,cy-16),(cx+15,cy+12),(cx-15,cy+12)],outline=col,width=3); d.ellipse([cx-4,cy-2,cx+4,cy+6],fill=col)
    else:
        d.arc([cx-15,cy-12,cx+15,cy+14],180,360,fill=col,width=3); d.line([(cx-15,cy+8),(cx+15,cy+8)],fill=col,width=3)
for i,(kick,title,body,src,col) in enumerate(cards):
    cx=312+(i%3)*234; cy=308+(i//3)*90
    rr([cx,cy,cx+226,cy+82],(255,255,255),(205,198,178),1,7); d.rectangle([cx,cy,cx+6,cy+82],fill=col)
    icon(cx+24,cy+24,i,col); txt(cx+46,cy+6,kick,B(8.5),col); txt(cx+46,cy+18,title,B(13.5),INK)
    para(cx+14,cy+36,body,R(9.3),200,11,3)
    txt(cx+14,cy+70,src,B(7.8),TEAL)

# ALSO 28, centre-right bottom
rr([312,676,1010,966],(255,252,240),(190,175,140),2,10)
txt(326,682,'ALSO TODAY — 28 MORE',B(16),INK); txt(996,685,'all Friday developments',R(10),TEAL,anchor='ra')
also=[
 'OECD lifts world growth to 3.2% in 2026, 3.3% in 2027-28 — OECD·Reuters',
 'EU duties: China tyres 23.89-24.01%, paper 28.8-70.5% — Reuters·MLex',
 'Mercosur leaders meet Montevideo amid Milei-Lula tension — Reuters·CNA',
 'Abby Choi ex-husband + 2 ex-in-laws: life jail — AP·BBC',
 'Ethiopia parliament: amended constitution effective 8 Dec — Abay/Fana·EBC',
 'Paris: ~40 nations vs Russia “shadow fleet”, fuel-ship sanctions — Reuters·Le Monde',
 'Estonia FM: would close Baltic to Russia if EU/NATO attacked — RND·DW',
 'Kyiv mourning day; power sometimes 700MW of 1,600MW needed — Reuters·SRN',
 '4 Syrian officers’ bodies reach Damascus; died Thu in Saudi — SANA·MEE',
 'Trump: Putin unlikely at Florida G20 14-15 Dec, Russia sends senior — AP·NYP',
 'Bolton sentencing Fri 09:30 EST; prosecutors seek 5 yrs + $2.25m — Reuters·AP',
 'Japan weighs ¥70tn / $439bn 5-yr defence budget vs ¥43tn plan — Reuters·TU',
 'France to back Tesla assisted-driving authorisation in EU, vote 15 Dec — Reuters·CB',
 '6 EU public banks plan ≥€500m defence infrastructure funds, 2027 — Reuters·Euronext',
 'Tesla sends assisted-driving upgrade to some China models Fri — Reuters·CNC',
 'Kioxia files US listing draft; buyback up to 25%, ¥2.2tn — Reuters·Morningstar',
 'AirAsia carbon surcharge RM2-RM15 intl passengers from 15 Jan — Reuters·AFP',
 'Sensex +429.57 (+0.52%) to 83,796.94; Nifty +50.40 to 25,698.90 — HBL·TB',
 'Europe opens lower: STOXX 600 -0.25% to 654.91, 08:00 GMT — Reuters·Sharecast',
 'Brent ~$93, gold ~$3,735/oz Fri snapshot amid US-Iran tension — MC·HBL',
 'Verstappen fastest Abu Dhabi FP1 1:26.381; Leclerc +0.254 — BBC·F1i',
 'Real Madrid extend captain Fede Valverde to 30 Jun 2031 — RM·Reuters',
 'Andhra chase 204/5 beat Punjab 203/8, first SMAT final — IANS·US',
 'KL Rahul replaces Shreyas Iyer as India ODI vice-captain vs SL — Reuters·ESPN',
 'Amarinder Singh quits BJP, returns to Congress after 5 yrs — HBL·Devdiscourse',
 'Esther Wanja Muthoni back in Kenya with baby after sentence quashed — PD·PS',
 'M5.3 quake 12:47 UTC, 113km NW of Lata, Solomons, 10km deep — USGS·ET',
 'Baroda 167/3 chase 162, beat Vidarbha by 7 wkts; final vs Andhra — HL·TWN',
]
for i,s in enumerate(also):
    cx=326+(i%2)*344; cy=708+(i//2)*18
    txt(cx,cy,f'{i+14:02d}',B(9),RED); para(cx+24,cy,s,R(9.2),312,11,1)

# map bottom-left, 13 pins
rr([14,694,300,966],(24,58,60),(14,38,40),2,10)
txt(26,702,'MAP · 13 LEAD PINS',B(13),(255,255,255))
# abstract continents
for poly in [[(35,760),(95,735),(130,770),(105,820),(65,845),(40,805)],[(95,850),(130,845),(145,900),(118,945),(98,905)],[(150,745),(205,730),(245,760),(230,800),(175,805),(150,780)],[(165,810),(215,805),(235,855),(205,920),(175,880)],[(235,790),(290,800),(292,845),(250,850)],[(250,885),(292,880),(290,925),(255,930)]]:
    d.polygon(poly,fill=(126,182,146),outline=(190,225,190))
pins=[(278,862),(205,748),(198,758),(190,790),(202,798),(188,742),(72,778),(238,812),(66,800),(48,790),(262,782),(258,770),(196,806)]
for i,(px,py) in enumerate(pins):
    d.ellipse([px-9,py-9,px+9,py+9],fill=RED,outline=(255,255,255),width=2); txt(px,py,str(i+1),B(9),(255,255,255),anchor='mm')
txt(26,940,'Pins match lead-card numbers 01-13.',R(9.5),(220,240,225))

# ticker bottom
d.rectangle([0,974,W,1024],fill=DARK); rr([14,986,92,1012],RED,None,1,5); txt(53,999,'TICKER',B(12),(255,255,255),anchor='mm')
para(104,982,'PAPUA 64 DEAD ANNOUNCED  ·  HORMUZ 3-TANKER CLAIM UNVERIFIED  ·  US PAYROLL -6,000  ·  RBI 6.00%  ·  BITCOIN ~$51,100  ·  OPENAI ~$50BN  ·  YOON 23 YEARS  ·  SAUDI INTERCEPTS MISSILE',B(12.5),900,16,2,(240,248,235))
out=os.path.join(os.path.dirname(os.path.abspath(__file__)),'entry.png'); img.save(out); print(out,img.size)
