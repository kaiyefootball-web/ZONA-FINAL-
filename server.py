"""FINAL ZONE • servidor de salas CS em memória."""
import asyncio, secrets, math, time, os, json
from pathlib import Path
from aiohttp import web
from types import SimpleNamespace as Obj

rooms={}
ARENAS=[
    [[-394.50848652928875, -337.76446985652274, 'BRISA'], [[-348.5001709484262, 0.106, -328.1605697418943], [-347.628279279197, 0.106, -330.0219683873028], [-347.8558050145043, 0.106, -326.10331610094454], [-345.5484056427171, 0.106, -327.7610931092708]], [[-440.5168021101513, 0.02052714221315935, -347.3683699711512], [-439.64491044092205, 0.0004083364479200278, -349.22976861655974], [-439.87243617622937, 0.0025051031557821323, -345.31111633020146], [-442.46447046275216, 0.09199133243533966, -348.4982319044319]]],
    [[108.37962354975856, -357.60172519202797, 'ALTO'], [[77.24639822055939, 1.371411410446359, -322.39203504000716], [78.1182898897886, 0.39258562832784566, -324.2534336854157], [77.89076415448132, 2.3654903259601894, -320.3347813990574], [75.29872986795849, 0.7772678650766321, -323.5218969732879]], [[140.1313730843383, 0.3, -389.18685636296453], [143.2549826338782, 0.3, -390.1428136577185], [137.93547095902443, 0.3, -387.9860263547851], [142.11053125568168, 0.3, -387.65103296774583]]],
    [[473.7592882281885, -52.20056645259947, 'MARÉ'], [[505.816652219936, 0.3, -20.885740449951104], [503.7750705452184, 0.3, -20.131223983593337], [502.3290805442917, 0.3, -21.81941088505269], [501.9710752974589, 0.3, -23.9965517159145]], [[435.76500585652167, 0.106, -85.02059985545154], [434.84854218587213, 0.106, -82.92073326265937], [435.3003042452522, 0.106, -87.55554901298161], [444.86982665977644, 0.3, -81.59223364893535]]],
    [[-104.32127348500391, -189.11535746297506, 'SERRA'], [[-117.28556456766161, 0.106, -143.93873566890858], [-116.4136728984324, 0.106, -145.8001343143171], [-116.64119863373968, 0.106, -141.88148202795884], [-119.23323292026251, 0.08, -145.0685976021893]], [[-91.27654994044816, 0.04240706793831184, -235.20769243215315], [-93.30465075494712, 0.0861324018006725, -235.42184119032225], [-89.40094481228205, 1.0903581940806024, -236.23592291524153], [-92.51774833046831, 0.5222304471554162, -237.52966708327043]]],
    [[-319.8976909994757, 142.03692477944978, 'VALE'], [[-311.6703759885057, 0.08, 189.77326002495576], [-309.2696017514512, 0.08, 189.91250179845983], [-313.7607192518163, 0.08, 189.97499503933645], [-312.4174689497501, 0.3, 184.9980824665743]], [[-328.53867897732334, 0.22997249201975165, 95.83807926609639], [-327.6667873080941, 0.21593658042813363, 93.97668062068786], [-327.89431304340144, 0.15701566980314346, 97.89533290704611], [-330.48634732992423, 0.39134489733805455, 94.70821733281565]]],
    [[-81.03257129090868, 389.2168494041599, 'AURORA'], [[-118.16013510111284, 0.106, 418.03600979302655], [-117.28824343188363, 0.106, 416.174611147618], [-117.51576916719091, 0.106, 420.0932634339763], [-120.10780345371374, 0.08, 416.90614785974583]], [[-44.31361934543496, 0.3, 354.97477131870215], [-41.32848952593061, 0.3, 354.4656526677371], [-48.3949404714364, 0.3, 355.3091723612243], [-46.464120200417845, 0.3, 353.8491439793482]]],
    [[274.9113424340783, 392.95185736914897, 'ENSEADA'], [[320.21587541708783, 0.032377556239233905, 411.38857974300197], [321.0234305449272, 0.15349677361293995, 413.5224806849808], [321.1636384292512, 0.1745255165848078, 409.4412829031011], [322.7404220755183, 0.41101562681976567, 412.14659475310333]], [[231.8959952125361, 0.106, 374.01301095733805], [232.76788688176532, 0.106, 372.1516123119295], [232.54036114645803, 0.106, 376.0702645982878], [230.49621195869094, 0.106, 376.0018817028252]]],
    [[394.2074661440688, -441.5854453397217, 'FAROL'], [[402.19611790954906, 0.08, -395.2693418446101], [403.0680095787783, 0.08, -397.13074049001864], [402.84048384347096, 0.08, -393.21208820366036], [400.2484495569482, 0.08, -396.3992037778908]], [[386.21881437858855, 0.08, -487.90154883483325], [387.0907060478178, 0.08, -489.7629474802418], [386.86318031251045, 0.08, -485.8442951938835], [384.27114602598766, 0.08, -489.031410768114]]],
    [[195.50017198852854, -187.1856045871954, 'BOSQUE'], [[207.19231050582388, 0.08, -141.66314972267412], [208.0642021750531, 0.08, -143.52454836808263], [207.83667643974582, 0.08, -139.60589608172438], [205.24464215322297, 0.08, -142.79301165595484]], [[183.8080334712332, 0.08, -232.70805945171668], [184.67992514046242, 0.08, -234.5694580971252], [184.45239940515512, 0.08, -230.65080581076694], [181.86036511863227, 0.08, -233.8379213849974]]],
]
now=time.monotonic
BUY,ROUND=15,100
# preço, pente, dano, intervalo mínimo
guns={0:(1500,30,24,.107),1:(900,32,17,.073),2:(1000,6,14,.82),3:(2200,5,86,1.45),
      4:(400,12,28,.29),16:(2400,75,22,.088),17:(1700,30,27,.062),19:(1900,15,40,.26),
      20:(1600,10,7,.36),21:(700,6,48,.42)}
armor=[0,33,50,66,70]
prices={'helm':[0,200,400,700,1100],'vest':[0,300,600,1000,1300]}
def send(player,k,**data):
    p=player
    if p.ws and not p.ws.closed:
        if p.out.full(): asyncio.create_task(p.ws.close())
        else:p.out.put_nowait(dict(k=k,**data))
def cast(room,event,**data):
    for p in room.players:send(p,event,**data)
def roster(r):
    return [dict(id=p.id,nome=p.name,arm=p.arm,hero=p.hero,look=p.look,skins=p.skins,time=p.team,on=bool(p.ws),k=p.k,m=p.m) for p in r.players]
def lobby(r):
    for p in r.players:send(p,'sala',cod=r.code,eu=p.id,dono=r.players[0].id,op=r.op,js=roster(r))
def score(r,event='p',**extra):
    cast(r,event,t=r.points.copy(),js=[[p.id,p.k,p.m] for p in r.players],falta=ROUND,**extra)
def setup(r,n,op):
    mode=op.get('itens',1)
    if type(mode)!=int or mode not in (0,1,2):mode=1
    old=getattr(r,'op',{}).get('lado')
    r.op=dict(cs=True,lado=n,max=n*2,times=True,x1=False,itens=mode,abates=4,tempo=2)
    if n!=old:
        for i,p in enumerate(r.players):p.team=i%2
def leave(p):
    r=p.room
    if not r:return
    if r.phase=='lobby':
        r.players.remove(p)
        p.room=None
        lobby(r)
    else:
        p.hp=0
        p.ws=None
        p.token=None
        lobby(r)
    if not any(j.ws for j in r.players):rooms.pop(r.code,None)
def bag(p):
    zero=[0]*3
    mag=[guns[g][1] if g>=0 else 0 for g in p.g]
    am=[guns[w][1]*8 if w in guns else 0 for w in range(22)]
    data=dict(id=p.id,g=p.g.copy(),r=[0,0,2 if p.epic else 0],si=zero)
    cast(p.room,'ar',**data)
    send(p,'iv',**data,nv=1,a=-1,s=p.slot,m=mag,am=am,sc=zero,ex=zero,it=[p.nade,0,p.kit,0,0],h=p.helm,v=p.vest,sh=armor[p.vest],co=0,din=p.cash)
def buy(p,t,v):
    if type(v)!=int or not 0<=v<=21:return
    if t=='gun' and v in guns:
        if v in p.g and (v!=4 or p.epic):return
        cost=guns[v][0]
        if cost>p.cash:return
        p.slot=2 if v in (4,21) else 0 if p.g[0]<0 else 1
        if p.slot==2:p.epic=v==4
        p.g[p.slot]=v
    elif t in prices and 1<=v<=4 and getattr(p,t)<v:
        cost=prices[t][v]
        if cost>p.cash:return
        setattr(p,t,v)
    else:return
    p.cash-=cost
    bag(p)
SPOTS=[[[[-346.5,0.106,-328.161],[-350.673,0,-326.166],[-348.214,0.106,-331.492],[-346.274,0.106,-325.274],[-352.343,0,-328.825],[-345.031,0.106,-330.391],[-344.085,0.106,-326.587],[-351.633,0,-323.574],[-349.311,0,-333.782],[-348.672,0.106,-322.022],[-352.595,0,-332.88],[-345.059,0.106,-322.465]],[[-438.517,0.001,-347.368],[-442.69,0.233,-345.374],[-440.231,0.008,-350.7],[-438.29,0.002,-344.482],[-444.36,0.238,-348.033],[-437.048,0,-349.599],[-436.102,0.001,-345.795],[-443.65,0.615,-342.782],[-441.328,0.047,-352.989],[-440.688,0.259,-341.23],[-444.612,0.17,-352.088],[-437.076,0.015,-341.673]]],[[[79.246,1.308,-322.392],[75.073,2.42,-320.397],[77.532,0,-325.723],[79.473,2.807,-319.505],[73.403,1.022,-323.057],[80.716,0.195,-324.622],[81.661,2.096,-320.818],[74.113,3.873,-317.805],[76.435,0,-328.013],[77.075,4.893,-316.253],[73.151,0,-327.112],[80.687,4.689,-316.697]],[[142.131,0.3,-389.187],[140.417,0,-392.518],[142.358,0.3,-386.3],[136.288,0,-389.851],[144.546,0.3,-387.613],[135.665,0,-387.298],[136.998,0,-384.6],[139.32,0,-394.808],[144.332,0,-393.514],[139.96,0.3,-383.048],[136.036,0,-393.906],[143.572,0.3,-383.492]]],[[[507.817,0,-20.886],[508.043,0,-17.999],[501.974,0.3,-21.55],[509.286,0,-23.116],[504.718,0,-16.701],[510.232,0,-19.312],[507.894,0,-25.438],[501.721,0.3,-25.605],[500.597,0,-17.087],[509.257,0,-15.19],[511.956,0,-23.911],[503.306,0,-14.42]],[[437.765,0,-85.021],[433.592,0.106,-83.026],[436.051,0,-88.352],[437.991,0,-82.134],[431.922,0.106,-85.685],[439.234,0,-87.251],[440.18,0,-83.447],[432.632,0.106,-80.434],[434.954,0.106,-90.642],[435.594,0.106,-78.882],[431.67,0.106,-89.74],[439.206,0,-79.325]]],[[[-115.286,0.08,-143.939],[-119.459,0.08,-141.944],[-117,0.08,-147.27],[-115.059,0.106,-141.052],[-121.129,0.08,-144.603],[-113.816,0.106,-146.169],[-112.871,0.106,-142.365],[-120.419,0.08,-139.352],[-118.097,0.106,-149.56],[-117.457,0.106,-137.8],[-121.381,0.08,-148.658],[-113.845,0.106,-138.243]],[[-89.277,0.227,-235.208],[-93.45,0,-233.213],[-90.991,1.945,-238.539],[-89.05,0,-232.321],[-95.12,0.178,-235.872],[-87.807,2.564,-237.438],[-86.862,0,-233.634],[-94.41,0,-230.621],[-92.088,3.309,-240.829],[-91.448,0,-229.069],[-95.372,0.95,-239.927],[-87.836,0,-229.512]]],[[[-309.67,0.08,189.773],[-313.844,0.08,191.768],[-309.444,0.08,192.66],[-315.513,0,189.109],[-308.201,0,187.543],[-313.778,0,185.782],[-307.256,0.08,191.347],[-314.803,0.08,194.36],[-311.842,0.08,195.912],[-308.23,0.08,195.469],[-318.149,0.3,187.877],[-305.281,0.08,192.907]],[[-326.539,0.1,95.838],[-330.712,0.229,97.833],[-328.253,0.324,92.507],[-326.312,0.084,98.725],[-332.382,0.672,95.174],[-325.07,0.063,93.608],[-324.124,0,97.412],[-331.672,0.154,100.425],[-329.35,0.53,90.217],[-328.71,0.045,101.977],[-332.634,0.713,91.119],[-325.098,0,101.533]]],[[[-116.16,0.08,418.036],[-120.333,0.08,420.031],[-117.874,0.106,414.705],[-115.934,0.08,420.923],[-122.003,0.08,417.372],[-114.691,0.106,415.806],[-113.745,0.106,419.61],[-121.293,0.08,422.623],[-118.971,0.106,412.415],[-118.331,0.106,424.175],[-122.255,0.08,413.317],[-114.719,0.106,423.731]],[[-46.487,0,356.97],[-44.028,0.3,351.644],[-42.087,0,357.861],[-48.157,0.3,354.31],[-39.03,0.3,353.744],[-47.447,0,359.561],[-45.125,0.3,349.354],[-44.485,0,361.113],[-40.873,0,360.67],[-37.925,0,358.108],[-51.473,0,359.032],[-48.306,0,362.571]]],[[[322.216,0.332,411.389],[318.043,0,413.383],[320.502,0.075,408.057],[322.442,0.359,414.275],[316.373,0,410.724],[323.685,0.553,409.158],[324.631,0.684,412.962],[317.083,0,415.975],[319.405,0,405.767],[320.045,0.007,417.527],[316.121,0,406.669],[323.657,0.536,417.084]],[[233.896,0.106,374.013],[229.723,0,376.008],[232.182,0.106,370.682],[234.122,0.106,376.9],[228.053,0,373.349],[235.365,0.106,371.783],[236.311,0.106,375.587],[228.763,0.08,378.6],[231.085,0.106,368.392],[231.725,0.08,380.152],[227.801,0,369.294],[235.337,0.106,379.708]]],[[[404.196,0.08,-395.269],[400.023,0.08,-393.275],[402.482,0.08,-398.601],[404.423,0.08,-392.383],[398.353,0.08,-395.934],[405.665,0.08,-397.5],[406.611,0.08,-393.695],[399.063,0.08,-390.683],[401.385,0,-400.89],[402.025,0.12,-389.131],[398.101,0.08,-399.989],[405.637,0.08,-389.574]],[[388.219,0.08,-487.902],[384.045,0.08,-485.907],[386.505,0.08,-491.233],[388.445,0.08,-485.015],[382.376,0.08,-488.566],[389.688,0.08,-490.132],[390.634,0.08,-486.328],[383.086,0.08,-483.315],[385.408,0.08,-493.523],[386.047,0,-481.763],[382.124,0.08,-492.621],[389.66,0.08,-482.206]]],[[[209.192,0.08,-141.663],[205.019,0.08,-139.668],[207.478,0.08,-144.994],[209.419,0.08,-138.777],[203.349,0.08,-142.328],[210.661,0.08,-143.893],[211.607,0.08,-140.089],[204.059,0.08,-137.076],[206.381,0.08,-147.284],[207.021,0.12,-135.525],[203.097,0.08,-146.383],[210.633,0.12,-135.968]],[[185.808,0.08,-232.708],[181.635,0.08,-230.713],[184.094,0.08,-236.039],[186.034,0.08,-229.821],[179.965,0.08,-233.373],[187.277,0.08,-234.938],[188.223,0.08,-231.134],[180.675,0.3,-228.121],[182.997,0.08,-238.329],[179.713,0.08,-237.428],[187.249,0.3,-227.013],[177.33,0.08,-234.604]]]]
def loadout(v):
    if isinstance(v,list) and len(v)==3 and all(type(i)==int and i in guns for i in v) and v[0]!=v[1] and all((i in (4,21))==(j==2) for j,i in enumerate(v)):
        return v.copy()
    return [0,3,4]

def distribute(r):
    r.items={}
    if r.op['itens']!=2:return
    layout=SPOTS[ARENAS.index(r.arena)]
    kinds=[0,1,2,3,16,17,19,20,21,0,1,2]
    secrets.SystemRandom().shuffle(kinds)
    for team in layout:
        for pos,w in zip(team,kinds):
            nid=len(r.items)+1
            r.items[nid]=[nid,w,*pos,0,0,0,0]
    cast(r,'L',l=list(r.items.values()))

def take(p,n):
    r=p.room
    if type(n)!=int or n not in r.items:return
    _,w,x,y,z,*_=r.items[n]
    if math.hypot(x-p.pos[0],z-p.pos[2])>4.3 or abs(y-p.pos[1])>3.3 or w in p.g:return
    j=2 if w==21 else p.g.index(-1) if -1 in p.g[:2] else p.slot if p.slot<2 else 0
    previous=p.g[j]
    p.g[j]=w
    p.slot=p.pos[5]=j
    del r.items[n]
    cast(r,'X',n=n)
    if previous>=0:
        r.nextItem+=1
        item=[r.nextItem,previous,x,y,z,0,0,0,0]
        r.items[r.nextItem]=item
        cast(r,'A',l=[item])
    bag(p)

def supplies(p,c):
    r=p.room
    if c[0]=='T' and len(c)>1:return take(p,c[1])
    if c[0]=='H' and len(c)>1:
        p.healing=now() if c[1] and p.kit and p.hp<200 else None
        return
    if c[0]=='kit':
        if p.healing is not None and now()-p.healing>=2.15 and p.kit and p.hp<200:
            p.hp=min(200,p.hp+130)
            p.kit-=1
        p.healing=None
    elif c[0]=='grenade' and p.nade and len(c)==4:
        _,delay,start,end=c
        if not number(delay) or not 0<=delay<=8 or not isinstance(start,list) or not isinstance(end,list) or len(start)!=6 or len(end)!=3:return
        if not all(number(v) for v in start+end) or math.dist(start[:3],p.pos[:3])>6 or math.dist(start[:3],end)>110 or math.hypot(*start[3:])>50:return
        p.nade-=1
        r.bombs.append((now()+delay,p,p.id,end))
        cast(r,'g',id=p.id,n=p.id,p=start,t=delay,fum=False)
    send(p,'supplies',kit=p.kit,nade=p.nade)

# Caixas de colisão exportadas da Ilha 09, agrupadas na ordem de ARENAS.
COVER=json.loads(Path(__file__).with_name('cover.json').read_text())
def sheltered(boxes,start,end):
    x,y,z=start
    dx,dy,dz=[b-a for a,b in zip(start,end)]
    for X,Z,Y,w,d,h,ca,sa in boxes:
        u,v=x-X,z-Z
        if abs(u)>w+d+8 or abs(v)>w+d+8 or max(y,end[1])<=Y or min(y,end[1])>=Y+h:continue
        lo,hi=.015,.985
        for p,t,r in ((u*ca-v*sa,dx*ca-dz*sa,w),(v*ca+u*sa,dz*ca+dx*sa,d),(y-Y-h/2,dy,h/2)):
            if abs(t)<1e-8:
                if abs(p)>r:break
                continue
            a,b=(-r-p)/t,(r-p)/t
            lo,hi=max(lo,min(a,b)),min(hi,max(a,b))
            if lo>=hi:break
        else:return True
    return False

def explosions(r):
    for bomb in r.bombs.copy():
        when,p,n,(x,y,z)=bomb
        if now()<when:continue
        r.bombs.remove(bomb)
        cast(r,'G',n=n,x=x,y=y,z=z,t=1)
        for a in r.players:
            if not a.hp or (a!=p and a.team==p.team):continue
            d=math.dist([x,y,z],[a.pos[0],a.pos[1]+1,a.pos[2]])
            if d>=8 or (d>1.6 and sheltered(COVER[ARENAS.index(r.arena)],(x,y,z),(a.pos[0],a.pos[1]+1,a.pos[2]))):continue
            dmg=round(118*(1-d/8)**.8*(.6 if a==p else 1))
            a.hp=max(0,a.hp-dmg)
            cast(r,'h',de=p.id,em=a.id,d=dmg,c=False)
            if not a.hp:
                if a!=p:
                    p.k+=1
                    p.cash+=300
                a.m+=1
                cast(r,'m',id=a.id,por=p.id,w=-1,o='Granada',c=False,aj=[])
                score(r)
        resolve(r)
        if r.phase!='fight':break


def newround(r):
    r.n+=1
    r.phase='buy'
    mode=r.op['itens']
    delay=BUY if mode==1 else 4
    r.bombs=[]
    r.nextItem=100
    r.until=now()+delay
    r.arena=r.order[(r.n-1)%len(r.order)]
    cast(r,'r',n=r.n,s=delay,city=r.arena[0])
    distribute(r)
    index=[0,0]
    for p in r.players:
        side=(p.team+r.n-1)%2
        x,y,z=r.arena[side+1][index[p.team]]
        index[p.team]+=1
        cx,cz,_=r.arena[0]
        p.pos=[x,y,z,math.atan2(cx-x,z-cz),0,2]
        p.motion=['',0,0,None]
        p.power=-1000
        p.used=set()
        p.hp=200 if p.ws else 0
        p.g=p.arm.copy() if mode==0 else [-1,-1,4]
        p.slot=p.pos[5]=0 if mode==0 else 2
        p.healing=None
        p.kit=p.nade=1
        p.helm=p.vest=0
        p.epic=False
        p.next=0
        p.cash=min(6000,p.cash+(1100 if r.n==1 else 2200))
        cast(r,'n',id=p.id,x=p.pos[0],y=y,z=z,f=p.pos[3],g=p.g.copy(),morto=not p.hp)
        bag(p)
    score(r)
def finish(r,w):
    if w>=0:r.points[w]+=1
    cast(r,'R',v=w+1)
    final=max(r.points)>=4 or not all(any(p.ws and p.team==t for p in r.players) for t in range(2))
    r.phase='end' if final else 'interval'
    r.until=now()+(12 if final else 4)
    score(r,'fim' if final else 'p',venceu=w)
def resolve(r,timeout=False):
    totals=[(len(team:= [p for p in r.players if p.team==t and p.hp>0]),sum(p.hp for p in team)) for t in range(2)]
    if timeout or min(totals)[0]==0:finish(r,-1 if totals[0]==totals[1] else int(totals[1]>totals[0]))
def shoot(p,c):
    r=p.room
    if p.slot>=3 or (w:=p.g[p.slot])<0 or now()<p.next-.035:return
    _,_,power,rate=guns[w]
    p.next=max(p.next,now())+rate
    ids=[]
    x,y,z,f=p.pos[:4]
    end=[x+math.sin(f)*60,y+1.4,z-math.cos(f)*60]
    for pair in (c[8] if len(c)>8 and isinstance(c[8],list) else [])[:9 if w in (2,20) else 1]:
        if not isinstance(pair,list) or len(pair)!=2:continue
        a=next((a for a in r.players if a.id==pair[0] and a.hp and a.team!=p.team),None)
        if not a:continue
        X,Y,Z=a.pos[:3]
        if w in (2,20) and math.hypot(X-x,Z-z)>46:continue
        head=bool(pair[1])
        d=round(power*(1.15 if w==4 and p.epic else 1)*(2.25*(1-[0,33,45,57,69][a.helm]/100) if head else 1-armor[a.vest]/100))
        a.hp=max(0,a.hp-d)
        ids.append(a.id)
        end=[X,Y+(1.65 if head else 1),Z]
        cast(r,'h',de=p.id,em=a.id,d=d,c=head)
        if not a.hp:
            p.k+=1
            a.m+=1
            p.cash+=300
            cast(r,'m',id=a.id,por=p.id,w=w,c=head,aj=[])
            score(r)
    cast(r,'f',id=p.id,w=w,p=end,h=ids)
    resolve(r)
def frames(p,qs):
    r=p.room
    for q in qs[:40]:
        if not p.hp or r.phase!='fight':return
        if not isinstance(q,list) or len(q)<10 or not isinstance(q[9],list) or len(q[9])!=7:continue
        x,y,z,f,b,s,n=q[9]
        if n!=r.n or not all(type(v) in (int,float) and abs(v)<1e6 for v in q[9]):continue
        cx,cz,_=r.arena[0]
        if not (math.hypot(x-cx,z-cz)<100 and -30<y<250 and s in range(4)):continue
        p.slot=int(s)
        p.pos=[x,y,z,f,int(b)&111,p.slot]
        p.motion=['',0,0,None]
        if len(q)>10:motion(p,q[10])
        for group in q[6:8]:
            if not isinstance(group,list):continue
            for c in group[:25]:
                if not c or not isinstance(c,list) or r.phase!='fight':continue
                if c[0]=='s':shoot(p,c)
                elif c[0] in ('T','H','kit','grenade'):supplies(p,c)
                else:ability(p,c)

def number(v):
    return type(v) in (int,float) and abs(v)<10000

def motion(p,m):
    if not isinstance(m,list) or len(m)!=5:return
    flags,act,left,dur,v=m
    if type(flags)!=int or not isinstance(act,str) or len(act)>40 or not number(left) or not number(dur):return
    flags &= 2048|256|[0,0,128,8192,0,512,1024][p.hero]
    kind=flags&(256|512|1024)
    if kind:
        size={256:4,512:13,1024:6}.get(kind)
        if not isinstance(v,list) or len(v)!=size:return
        for i,t in enumerate(v):
            if kind==1024 and i==3:
                if not isinstance(t,str) or len(t)>32:return
            elif not number(t):return
        if v[1] not in {256:range(4),512:range(3),1024:range(-1,3)}[kind]:return
    else:v=None
    p.pos[4]|=flags
    p.motion=[act,left,dur,v]

KICKS=dict(meia_lua_frente=20,queixada=20,mortal_frente=32,martelo=24,folha=34,rasteira=18,au_batido=28,armada=28,pirueta=36,mortal_chute=34,compasso=34,bencao=22,parafuso=42)
def ability(p,c):
    r=p.room
    name=c[0]
    age=now()-p.power
    if name=='power':
        if age>=59:
            p.power=now()
            p.used.clear()
        return
    x,y,z,f=p.pos[:4]
    if name=='wall' and p.hero==1 and age<2 and name not in p.used:
        p.used.add(name)
        for other in r.players:
            if other!=p:send(other,'w',id=p.id,x=x,y=y,z=z,f=f)
        return
    if len(c)<2:return
    a=next((b for b in r.players if b.id==c[1] and b.team!=p.team and b.hp),None)
    if not a:return
    dx,dy,dz=[a.pos[i]-p.pos[i] for i in range(3)]
    dist=math.hypot(dx,dz)
    if name=='light' and p.hero==4 and age<2.5 and dist<12 and a.id not in p.used:
        p.used.add(a.id)
        cast(r,'e',t='cego',id=a.id)
        return
    if name=='cut' and p.hero==0 and age<1 and dist<19 and abs(dy)<4 and a.id not in p.used:
        p.used.add(a.id)
        dmg,label=50,'Corte'
    elif name=='kick' and p.hero==6 and age<11 and dist<5 and abs(dy)<3 and len(c)==4 and c[2] in KICKS and type(c[3])==int:
        if (a.id,c[3]) in p.used or now()<getattr(a,'kicked',0):return
        p.used.add((a.id,c[3]))
        a.kicked=now()+.3
        dmg,label=round(KICKS[c[2]]*.6),'Capoeira'
        force=(2.5 if c[2]=='bencao' else .55)*1.48/max(.1,dist)
        send(a,'e',t='push',id=a.id,x=dx*force,z=dz*force)
        if c[2] in ('rasteira','parafuso','mortal_frente','mortal_chute'):send(a,'e',t='tomba',id=a.id)
    else:return
    a.hp=max(0,a.hp-dmg)
    cast(r,'h',de=p.id,em=a.id,d=dmg,c=False)
    if not a.hp:
        p.k+=1
        a.m+=1
        p.cash+=300
        cast(r,'m',id=a.id,por=p.id,w=-1,o=label,c=False,aj=[])
        score(r)
        resolve(r)

def handle(p,m):
    k=m.get('k')
    r=p.room
    def error(msg):send(p,'erro',m=msg)
    if k=='ping':return send(p,'pong',t=m.get('t'),s=now()*1000)
    if k=='sair':return leave(p)
    if not r:
        if k=='criar':
            op=m['op']
            if not op.get('cs'):return error('Este servidor é exclusivo para CS. Escolha CS em Modo.')
            n=op['lado']
            if type(n)!=int or n not in (1,2,3,4):return error('Formato inválido')
            while (code:=''.join(secrets.choice('ABCDEFGHJKLMNPQRSTUVWXYZ23456789') for _ in range(5))) in rooms:pass
            rooms[code]=r=Obj(code=code,phase='lobby',players=[],serial=0,points=[0,0],n=0)
            setup(r,n,m['op'])
        elif k=='entrar':
            r=rooms.get(m['cod'])
            if not r:return error('Sala não encontrada.')
            if r.phase!='lobby':return error('Partida já iniciada.')
            if len(r.players)>=r.op['max']:return error('Sala cheia.')
        else:return
        p.room=r
        r.serial+=1
        p.id=r.serial
        p.team=min(range(2),key=lambda t:sum(j.team==t for j in r.players))
        p.name=str(m.get('nome','Jogador'))[:14]
        p.hero=int(m['hero']) if m.get('hero') in range(7) else 0
        p.arm=loadout(m.get('arm'))
        p.look=0
        p.skins=[0]*22
        p.k=p.m=p.cash=p.hp=0
        p.ready=False
        p.token=secrets.token_urlsafe(24)
        r.players.append(p)
        send(p,'ficha',ficha=p.token)
        return lobby(r)
    if r.phase=='lobby':
        if k=='arm' and r.op['itens']==0:
            p.arm=loadout(m.get('v'))
        elif k=='time':
            p.team=1-p.team
        elif p is not r.players[0]:return
        elif k=='tira':
            j=next((j for j in r.players[1:] if j.id==m['id']),None)
            if j:send(j,'erro',m='O dono removeu você.',fora=1);leave(j)
        elif k=='op':
            n=m['op']['lado']
            if not m['op'].get('cs'):return error('Servidor exclusivo para CS.')
            if type(n)!=int or n not in (1,2,3,4) or len(r.players)>2*n:return error('Há jogadores demais para este formato.')
            setup(r,n,m['op'])
        elif k=='comecar':
            if any(sum(j.team==t and bool(j.ws) for j in r.players)!=r.op['lado'] for t in range(2)):return error('Complete e equilibre os times.')
            r.phase='loading'
            r.until=now()+120
            r.order=secrets.SystemRandom().sample(ARENAS,len(ARENAS))
            x,z,city=r.order[0][0]
            cast(r,'vai',x1=True,x=x,z=z,r=90,cidade=city,op=r.op,js=roster(r))
            return
        lobby(r)
    elif k=='pronto' and r.phase=='loading':
        p.ready=True
        if all(j.ready for j in r.players):newround(r)
        else:cast(r,'aguarde',m=f'CARREGANDO • {sum(j.ready for j in r.players)}/{len(r.players)}')
    elif k=='i' and r.phase=='fight':frames(p,m['q'])
    elif k=='cp' and r.op['itens']==1 and r.phase=='buy' and p.hp:buy(p,m['t'],m['v'])
def tick(r):
    left=r.until-now()
    if left<=0:
        if r.phase in ('loading','end'):
            cast(r,'retorno')
            rooms.pop(r.code,None)
            return
        if r.phase=='interval':newround(r)
        elif r.phase=='buy':r.phase='fight';r.until=now()+ROUND
        elif r.phase=='fight':resolve(r,True)
    if r.phase=='loading':return
    if r.phase=='fight':explosions(r)
    if r.phase=='fight':resolve(r)
    sec=max(0,math.ceil(r.until-now())) if r.phase=='fight' else ROUND
    rows=[[p.id,*p.pos[:4],p.pos[4]|(0 if p.hp else 16),*p.motion[:3],p.pos[5],p.hp,armor[p.vest],p.motion[3]] for p in r.players]
    for p in r.players:send(p,'s',p=rows,g=sec,t=now()*1000,z=[90,r.n,0,sec,0],life=p.hp,buy=max(0,r.until-now()) if r.phase=='buy' else 0)
async def loop():
    while True:
        await asyncio.sleep(.05)
        for r in list(rooms.values()):
            if r.phase!='lobby':tick(r)
async def writer(ws,out):
    while True:await ws.send_json(await out.get())
async def socket(req):
    ws=web.WebSocketResponse(heartbeat=20,max_msg_size=32768)
    await ws.prepare(req)
    out=asyncio.Queue(200)
    p=Obj(ws=ws,room=None,out=out)
    task=asyncio.create_task(writer(ws,out))
    send(p,'oi',cs=1,itens=1,x1=1)
    try:
        async for frame in ws:
            if frame.type!=web.WSMsgType.TEXT:break
            try:
                m=json.loads(frame.data)
                if m.get('k')=='volta' and not p.room:
                    j=next((j for r in rooms.values() for j in r.players if j.token and j.token==m.get('ficha') and not j.ws),None)
                    if not j:send(p,'semvolta');continue
                    p=j;p.ws=ws;p.out=out
                    r=p.room
                    lobby(r)
                    if r.n:
                        send(p,'r',s=max(0,r.until-now()) if r.phase=='buy' else 0,n=r.n,city=r.arena[0])
                        send(p,'n',id=p.id,x=p.pos[0],y=p.pos[1],z=p.pos[2],f=p.pos[3],morto=True,g=p.g)
                        if r.op['itens']==2:send(p,'L',l=list(r.items.values()))
                        bag(p);score(r)
                else:handle(p,m)
            except (TypeError,ValueError,KeyError,AttributeError,IndexError,OverflowError,RecursionError):send(p,'erro',m='Mensagem inválida.')
    finally:
        task.cancel()
        if p.room and p.ws is ws:
            r=p.room
            p.ws=None
            if r.phase=='lobby':
                lobby(r)
                async def expire(player):
                    await asyncio.sleep(15)
                    if not player.ws:leave(player)
                asyncio.create_task(expire(p))
            else:
                p.hp=0
                lobby(r)
    return ws
async def home(req):return web.FileResponse(Path(__file__).with_name('FINAL_ZONE_CS.html'))
async def status(req):return web.json_response({'fz':1,'cs':1,'csOnly':True})
async def run(app):
    t=asyncio.create_task(loop())
    yield
    t.cancel()
app=web.Application()
app.add_routes([web.get('/',home),web.get('/fz',status),web.get('/ws',socket)])
app.cleanup_ctx.append(run)
if __name__=='__main__':web.run_app(app,host='0.0.0.0',port=int(os.getenv('PORT','8080')))
