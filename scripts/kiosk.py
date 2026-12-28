"""Muziekkiosk op het plein voor Thalia, toestand 1962. Wordt door bouw_thalia.py ingelezen NA het omrekenen: dit bestand is in echte mm.
Los aan en uit te zetten: hoofdgroep '7 Muziekkiosk' (alle namen beginnen met 'Muziekkiosk').
[F] = RCE-foto 1962 (WBA STHA060), [G] = foto ca. 1885 met Thalia en kiosk samen (WBA STHA054), [A] = aangenomen.
Plek en maat: camera's van [F] en [G] samen teruggerekend. Plek +-2 m, maten +-7%. De achtkant staat evenwijdig aan de voorgevel.
Details: [N] = personeelsfoto 1940, recht van voren (RINR012); [S] = foto 1976 (ST06887-25D); [M] = marktfoto 1977, kolom en leuning van dichtbij (ST07875-16)."""
GK='7 Muziekkiosk'; KX_,KY_=-2060,-25100
RK=4430; RL=5540; CB=math.cos(math.pi/8); SB=math.sin(math.pi/8); AK,AL=RK*CB,RL*CB; HK,HL=RK*SB,RL*SB      # straal hoeken kolommen / dakrand, vlakafstanden, halve zijden
def aan_(az,r=0,z=0): a=math.radians(az); n=V(math.sin(a),math.cos(a),0); return frame(n,V(KX_,KY_,z)+n*r)
HOEK=[22.5+45*k for k in range(8)]; VAK=[45*k for k in range(8)]                                               # azimut vanaf de as naar Thalia
ach=lambda R:Polygon([(KX_+R*math.sin(math.radians(a)),KY_+R*math.cos(math.radians(a))) for a in HOEK])
vp=lambda Q,d,y=0:pp(Q,y,y+d)                                                                                 # plaatje in het gevelvlak (x,z), dikte naar binnen
ringk=lambda x,z,r,d:shapely.Point(x,z).buffer(r,12).difference(shapely.Point(x,z).buffer(r-d,12))
kz=lambda nm,s,kl,sub='Voet en vloer':zet('Muziekkiosk - '+nm,s,GK+'/'+sub,kl)
kr_=lambda nm,s,ms,kl,sub:reeks('Muziekkiosk - '+nm,s,ms,GK+'/'+sub,kl)
def glad(P,n=6):                                # Catmull-Rom door de gemeten punten
    P=[np.array(q,float) for q in P]; Q=[P[0]]+P+[P[-1]]; o=[]
    for a,b,c,d in zip(Q,Q[1:],Q[2:],Q[3:]): o+=[tuple(.5*(2*b+(c-a)*s+(2*a-5*b+4*c-d)*s*s+(3*b-a-3*c+d)*s**3)) for s in np.linspace(0,1,n,endpoint=False)]
    return o+[tuple(P[-1])]
# ---------------------------------------------------------------- voet [F]
VL=1420; PT=2200
vent=[shapely.box(-380,590,380,950)]; ROO=[45,135,225,315]                                                    # [F,G] roosters om en om
w=plan(ach(RK+110),0,VL-90)
for a in ROO: w=w.cut(_tr(box(-380,380,-60,260,590,950),aan_(a,(RK+110)*CB)))
kz('voet',w,'stuc2'); kz('plint',plan(ach(RK+135).difference(ach(RK+60)),0,430),'cement'); kz('vloer',comp([plan(ach(RK+165),VL-90,VL-20),plan(ach(RK+140),VL-20,VL)]),'cement')
kr_('rooster omlijsting',vp(shapely.box(-480,490,480,1050).difference(vent[0]),40,-32),[aan_(a,(RK+110)*CB) for a in ROO],'stuc2','Voet en vloer')
kr_('rooster',comp([vp(uu([shapely.affinity.rotate(sbox(-900,770+i*62-6,900,770+i*62+6),f*45,origin=(0,770)) for f in(-1,1) for i in range(-14,15)]).intersection(vent[0]),10,60),box(-380,380,200,210,590,950)]),[aan_(a,(RK+110)*CB) for a in ROO],'ijzer','Voet en vloer')
kr_('penant',comp([box(-168,168,-168,168,z0+8,z1) for z0,z1 in((0,430),(430,790),(790,1150),(1150,VL-20),(VL,PT-130))]+[box(-158,158,-158,158,0,PT-130),box(-190,190,-190,190,PT-130,PT-95),box(-222,222,-222,222,PT-95,PT-20),box(-205,205,-205,205,PT-20,PT)]),[aan_(a,RK) for a in HOEK],'stuc2','Voet en vloer')
# trap aan de kerkkant: op geen enkele foto te zien [A]
kz('trap (aangenomen)',_tr(comp([box(-620,620,-(8-i)*290,150,i*VL/8,(i+1)*VL/8) for i in range(8)]),aan_(180,(RK+165)*CB)),'hardsteen')
# leuning: buis met een strook krullen erop [F]; open bij de trap
S_=HK-160; LZ=1985+26; NB=6; bw=S_/NB; cr=30
def vol(cx,cz,r,a0,draai_,rich,d=4.,n=30): return shapely.LineString([(cx+(r*(1-.78*q))*math.cos(math.radians(a0)+rich*draai_*2*math.pi*q),cz+(r*(1-.78*q))*math.sin(math.radians(a0)+rich*draai_*2*math.pi*q)) for q in np.linspace(0,1,n)]).buffer(d,cap_style=2)      # krul die naar binnen draait
bg_=lambda c:[shapely.LineString([(c+x,LZ+4+88*(1+math.cos(math.pi*x/(bw-cr)))/2) for x in np.linspace(-bw+cr,bw-cr,25)]).buffer(4,cap_style=2)]+[vol(c+f*(bw-cr),LZ+4+cr,cr,-90,1.35,f) for f in(-1,1)]
krul=uu([q for i in range(NB) for q in bg_(-S_+bw*(2*i+1))])                                                   # [M] bogen van plat ijzer, aan beide einden opgekruld
kr_('leuning',comp([buis((-S_-10,0,1985),(S_+10,0,1985),26),vp(krul,30,-15)]+[draai([(26,-14),(46,-14),(46,0),(26,0)]).transformGeometry(App.Matrix(0,0,f,f*(S_-2),1,0,0,0,0,1,0,1985)) for f in(-1,1)]),[aan_(a,AK) for a in VAK if a!=180],'ijzer','Kolommen en ijzerwerk')
# ---------------------------------------------------------------- gietijzeren kolommen [F]
ster=lambda r0,r1,z0,z1:Part.Face(Part.makePolygon([V((r0 if i%2 else r1)*math.cos(i*math.pi/16),(r0 if i%2 else r1)*math.sin(i*math.pi/16),z0) for i in list(range(32))+[0]])).extrude(V(0,0,z1-z0))
achtk=lambda r,z0,z1:Part.Face(Part.makePolygon([V(r*math.cos((i+.5)*math.pi/4),r*math.sin((i+.5)*math.pi/4),z0) for i in list(range(8))+[0]])).extrude(V(0,0,z1-z0))
# [S,M] baluster met twee ringen acanthustongen, achtkante schacht, kapiteel waar de consoles tegenaan lopen
BAL=[(0,2310),(88,2312),(110,2330),(116,2355),(108,2380),(86,2392),(78,2402),(94,2412),(97,2428),(80,2442),(73,2458),(82,2480),(94,2515),(95,2545),(88,2600),(79,2650),(77,2680),(84,2690),(80,2705),(92,2760),(98,2810),(95,2870),(86,2940),(80,3000),(81,3050),(90,3095),(98,3125),(88,3134),(0,3135)]
def Rb(z): return float(np.interp(z,[q[1] for q in BAL[1:-1]],[q[0] for q in BAL[1:-1]]))
def tong(phi,z0,z1,b0,b1,h=9,w=7):              # opgelegde lus: rond aan een kant (z0), open naar z1
    n=11; P=[(phi+b0*math.cos(q),z0+(b0*90)*(1+math.sin(q))) for q in np.linspace(-math.pi/2,0,5)]; zt=P[-1][1]; P+=[(phi+b0+(b1-b0)*q,zt+(z1-zt)*q) for q in np.linspace(0,1,n)[1:]]; P=[(2*phi-a,z) for a,z in P[::-1]]+P[1:]
    pt=lambda a,z,e:((Rb(z)+e)*math.cos(a),(Rb(z)+e)*math.sin(a),z); T_=[]; rij=[]
    for i,(a,z) in enumerate(P):
        a0,z0_=P[max(i-1,0)]; a2,z2=P[min(i+1,len(P)-1)]; da,dz=(a2-a0)*85,z2-z0_; q=math.hypot(da,dz) or 1; na,nz=-dz/q,da/q
        rij.append([pt(a+na*w/85,z+nz*w,-3),pt(a,z,h),pt(a-na*w/85,z-nz*w,-3)])
    for A_,B_ in zip(rij,rij[1:]):
        for k in(0,1): T_+=[(A_[k],A_[k+1],B_[k+1]),(A_[k],B_[k+1],B_[k])]
    return T_
rel=[d for k in range(8) for d in tong(k*math.pi/4,2715,3120,.27,.33)+tong(k*math.pi/4,2470,2672,.26,.33)+tong((k+.5)*math.pi/4,2900,3120,.10,.05,7,5)]
mesh('Muziekkiosk - kolom acanthustongen',rel,GK+'/Kolommen en ijzerwerk','ijzer',[aan_(a,RK) for a in HOEK])
kap=Part.makeLoft([Part.makePolygon([V(x*b,y*b,z) for x,y in((-1,-1),(1,-1),(1,1),(-1,1),(-1,-1))]) for b,z in((70,4045),(84,4080),(84,4780),(104,4870),(112,4890))],True,True)
kol_k=comp([achtk(126,PT,2312),draai(BAL),achtk(80,3130,3150),ster(77,71,3150,3960),draai([(0,3960),(70,3960),(84,3975),(84,3998),(72,4010),(72,4045),(0,4045)]),kap,box(-112,112,-112,112,4890,4960)]+[_tr(box(-34,34,-96,-83,4085,4770),kwart(k)) for k in range(4)])
kr_('kolom',kol_k,[aan_(a,RK) for a in HOEK],'ijzer','Kolommen en ijzerwerk')
# [S] boog met consoles: grote ring, kleinere ring, daarna krullen die naar het midden toe kleiner worden
E_=HK-88; BB,BH=4060,868; bgz=lambda x:BB+BH*math.sqrt(max(0,1-(x/E_)**2)); bl=shapely.LineString([(E_*math.cos(q),BB+BH*math.sin(q)) for q in np.linspace(0,math.pi,81)]); TOP=4928
def raak(x):                                    # straal van een ring die de bovenregel en de boog raakt
    a,b=1.,400.
    for _ in range(40): m=(a+b)/2; a,b=(m,b) if bl.distance(shapely.Point(x,TOP-m))>m else (a,m)
    return a
con=[bl.buffer(12,cap_style=2),sbox(-HK+60,TOP,HK-60,4960)]; r1=raak(1395); x1=1395; x2=x1-r1
for _ in range(30): x2=x1-math.sqrt(max(0,(r1+raak(x2))**2-(r1-raak(x2))**2))
r2=raak(x2)
for f in(-1,1):
    con+=[ringk(f*x,TOP-r+3,r+5,12) for x,r in((x1,r1),(x2,r2))]
    x=x2-r2
    for i in range(7):
        h=TOP-bgz(x-40)-6
        if h<24: break
        r=h*.40; cx=x-r; con+=[vol(f*cx,TOP-8-r,r,90 if i%2==0 else -90,1.5,f*(1 if i%2==0 else -1),4.5)] if i%2==0 else [vol(f*cx,bgz(cx)+14+r,r,-90,1.5,-f,4.5)]
        con+=[shapely.LineString([(f*(cx-r*2.6*q),TOP-8-(h-10)*(.5-.5*math.cos(math.pi*q)) if i%2==0 else bgz(cx-r*2.6*q)+12+(TOP-8-bgz(cx-r*2.6*q)-12)*(.5-.5*math.cos(math.pi*q))) for q in np.linspace(0,1,12)]).buffer(4.5)]; x-=2.4*r
    kx=E_-4; con+=[vol(f*(kx-58),4478,56,0,1.9,f,6),vol(f*(kx-26),4268,28,0,1.6,f,5),shapely.LineString(glad([(f*(kx-2),4478),(f*(kx-5),4560),(f*(kx-15),4650),(f*(x1+r1+4),TOP-r1),(f*(x1+r1*.94+4),TOP-r1*.62)])).buffer(6),shapely.LineString([(f*(kx+2),4268),(f*(kx-4),4340),(f*(kx-52),4424)]).buffer(5)]
con=uu(con).intersection(sbox(-HK+50,4040,HK-50,4960)).difference(shapely.LineString([(0,0),(1,0)])); boven=Polygon([(-HK,4040),(-E_-12,4040)]+[(x,bgz(x)-13) for x in np.linspace(-E_-12,E_+12,90)]+[(E_+12,4040),(HK,4040),(HK,4970),(-HK,4970)]).buffer(0)
con=con.intersection(boven); kr_('consoles en boog',vp(con,26,-13),[aan_(a,AK) for a in VAK],'ijzer','Kolommen en ijzerwerk')
kz('ringbalk',plan(ach(RK+70).difference(ach(RK-70)),4960,5030),'ijzer','Kolommen en ijzerwerk')
# ---------------------------------------------------------------- dakrand: kroonlijst, lambrekijn, kantelen, hoekstijlen [F]
GD_='Dak'; kz('plafond',plan(ach(RL-60),5030,5060),'luikwit',GD_)
kz('dakrand - lijsten',comp([plan(ach(RL+u1).difference(ach(RL-60)),z0,z1) for u1,z0,z1 in((38,5150,5172),(22,5172,5200),(20,5372,5396),(46,5396,5420),(30,5420,5440))]),'ijzer',GD_); kz('dakrand - fries',comp([plan(ach(RL).difference(ach(RL-55)),5140,5372),plan(ach(RL-75).difference(ach(RL-130)),5060,5150)]),'zink',GD_)
st_=2*HL/8; ti=[i*st_ for i in range(-3,4)]; ci=[(i+.5)*st_ for i in range(-4,4)]                               # [N,F] 7 hele punten per zijde en een halve bij elke hoek, spitsen er precies tussenin
kr_('dakrand - felsen',comp([box(x-9,x+9,-12,0,5200,5372) for x in [(j+.5)*st_/2 for j in range(-8,8)]]),[aan_(a,AL) for a in VAK],'lood',GD_)
def tand(x):
    h=[(137,5150),(137,5040),(146,5012),(134,4980),(104,4940),(66,4885),(34,4822),(0,4758)]; P=Polygon([(x-a,z) for a,z in h]+[(x+a,z) for a,z in h[::-1]])
    blad=lambda f:Polygon([(x+f*20,4918),(x+f*30,4990),(x+f*58,5042),(x+f*104,5078),(x+f*84,5024),(x+f*56,4966)]).buffer(-3).buffer(5)
    g=[shapely.Point(x,5106).buffer(17,8),Polygon([(x-7,4908),(x-17,4985),(x,5062),(x+17,4985),(x+7,4908)]).buffer(3),blad(1),blad(-1)]
    return P.difference(uu(g))
lam=uu([sbox(-HL+4,5118,HL-4,5150)]+[tand(x) for x in ti]+[tand(f*HL) for f in(-1,1)]+[shapely.Point(x,5072).buffer(84,20) for x in ci]).difference(uu([shapely.Point(x,5070).buffer(29,12) for x in ci])).intersection(sbox(-HL+4,4700,HL-4,5150))
kr_('lambrekijn',vp(lam,9,-6),[aan_(a,AL) for a in VAK],'zink',GD_)
dr=lambda x,b,h,z0=5440:Polygon([(x-b,z0),(x,z0+h),(x+b,z0)])
kan=uu([sbox(-HL+60,5440,HL-60,5490)]+[dr(x,96,555).union(sbox(x-86,5440,x+86,5500)).difference(uu([dr(x,50,225,5520),shapely.Point(x,5775).buffer(9,8)])) for x in ci]+[dr(x,150,205).difference(dr(x,46,62,5516)) for x in ti]+[shapely.Point(x+f*150,5500).buffer(26,8) for x in ci for f in(-1,1)]).intersection(sbox(-HL+60,5440,HL-60,6100))
kr_('kantelen',vp(kan,9,10),[aan_(a,AL) for a in VAK],'zink',GD_)
hs=draai([(0,4406),(40,4430),(62,4500),(62,4555),(44,4590),(44,4618),(68,4640),(68,4955),(82,4980),(82,5110),(94,5130),(94,5200),(80,5215),(80,5365),(100,5380),(100,5445),(84,5460),(84,5640),(98,5660),(98,5700),(52,5730),(44,5762),(70,5810),(78,5870),(62,5930),(34,5975),(28,6010),(20,6060),(0,6163)])   # [N]
kr_('hoekstijl',hs,[aan_(a,RL) for a in HOEK],'ijzer',GD_)
kz('regenpijpen',comp([_tr(comp([buis((0,0,0),(0,0,z1),40)]+[draai([(52,z),(52,z+40)]) for z in(60,1500,3000,4300)]),aan_(a,r)) for a,r,z1 in((22.5,RL-90,4800),(112.5,RK+330,5030))]),'lood',GD_)
# ---------------------------------------------------------------- koepel [F,G]
PRF=[(5230,5400),(5080,5640),(4910,5960),(4700,6330),(4450,6710),(4150,7080),(3780,7440),(3330,7780),(2800,8080),(2200,8330),(1520,8530),(780,8670),(260,8730)]
def koepel(P_,z_on):
    r=[[(KX_+R*math.sin(math.radians(a)),KY_+R*math.cos(math.radians(a)),z) for a in HOEK] for R,z in P_]; v=[r[0],r[-1]]
    for A_,B_ in zip(r,r[1:]): v+=[[A_[i],A_[(i+1)%8],B_[(i+1)%8],B_[i]] for i in range(8)]
    return veelvlak(v)
knip=6; kz('koepel',koepel(PRF,0),'zink',GD_)
gl=[(R+16,z+16) for R,z in PRF[knip:]]; kz('koepel - gladde kap',koepel([(PRF[knip][0]-30,PRF[knip][1]-60),(PRF[knip][0]+22,PRF[knip][1]-26)]+gl,0),'lood',GD_)      # [F] bovenste deel in 1962 glad bekleed; op een kaart uit 1904 loopt het ruitpatroon door tot de top
# [S,N] ruitvormige zinken platen die over elkaar vallen, als leien: een dakvlak, 8x geplaatst. u = langs de dakrand, s = langs het profiel omhoog
pn=[(R*CB,z) for R,z in PRF[:knip+1]]; sl=np.r_[0,np.cumsum([math.hypot(b[0]-a[0],b[1]-a[1]) for a,b in zip(pn,pn[1:])])]
def opvl(u,s,h):
    i=min(max(int(np.searchsorted(sl,s))-1,0),len(pn)-2); t=(s-sl[i])/(sl[i+1]-sl[i]); a,b=pn[i],pn[i+1]; n=np.array([-(b[1]-a[1]),b[0]-a[0]])/(sl[i+1]-sl[i]); n=-n if n[1]<0 else n
    return (u,-(a[0]+t*(b[0]-a[0]))-abs(n[0])*h,a[1]+t*(b[1]-a[1])+abs(n[1])*h)
breed=lambda s:np.interp(s,sl,[R*SB for R,_ in PRF[:knip+1]])-30
tri=[]; ruw,ruh=530.,620.; OV=34; VLAK=Polygon([(-breed(s),s) for s in np.linspace(0,sl[-1],25)]+[(breed(s),s) for s in np.linspace(sl[-1],0,25)])
def plaat(cu,cs):                               # bovenhoek onder de platen erboven, onderpunt ligt los over de platen eronder
    P=Polygon([(cu,cs+ruh/2),(cu-ruw/2-OV/2,cs),(cu-ruw/2-OV/2+8,cs-OV*.6),(cu-26,cs-ruh/2-OV+26),(cu,cs-ruh/2-OV-6),(cu+26,cs-ruh/2-OV+26),(cu+ruw/2+OV/2-8,cs-OV*.6),(cu+ruw/2+OV/2,cs)]).intersection(VLAK)
    if P.is_empty or P.area<900: return []
    hg=lambda s:5+34*min(1.1,max(0,(cs+ruh/2-s)/ruh)); pt=lambda q,e=0:tuple(opvl(q[0],q[1],hg(q[1])+e)); o=[]; sn=np.linspace(P.bounds[1],P.bounds[3],7)
    for a,b in zip(sn,sn[1:]):
        for g in getattr(P.intersection(sbox(cu-ruw,a,cu+ruw,b)),'geoms',[P.intersection(sbox(cu-ruw,a,cu+ruw,b))]):
            if g.geom_type!='Polygon' or g.area<1: continue
            r=list(shapely.geometry.polygon.orient(g).exterior.coords)[:-1]; o+=[(pt(r[0]),pt(r[k]),pt(r[k+1])) for k in range(1,len(r)-1)]
            for p_,q_ in zip(r,r[1:]+r[:1]):
                if abs(p_[1]-q_[1])<1e-6 and min(abs(p_[1]-sn[1:-1]))<1e-6: continue                          # snede binnen de plaat
                o+=[(pt(p_,-13),pt(q_,-13),pt(q_)),(pt(p_,-13),pt(q_),pt(p_))]
    return o
for r_ in range(0,int(sl[-1]/(ruh/2))+3):
    for k in range(-6,7): tri+=plaat((k+(.5 if r_%2==0 else 0))*ruw,r_*ruh/2)
mesh('Muziekkiosk - ruitplaten dak',tri,GK+'/'+GD_,'zink',[aan_(a) for a in VAK])
kr_('hoekkepers',comp([buis((x,-R1-4,z1+4),(x,-R2-4,z2+4),21) for x in(-36,36) for (R1,z1),(R2,z2) in zip(PRF,PRF[1:])]),[aan_(a) for a in HOEK],'zink',GD_)      # [N,S] dubbele roede op elke hoek
# ---------------------------------------------------------------- bekroning: vaas met lier, gezicht naar Thalia [F]
kz('vaas',draai([(0,8690)]+glad([(330,8700),(300,8765),(215,8845),(110,8895),(72,8925),(70,8955),(104,8985),(100,9005),(138,9050),(146,9095),(118,9150),(70,9195),(46,9250)],4)+[(0,9250)]).translated(V(KX_,KY_,0)),'lood','Bekroning')
LZ0=9238; sp=lambda P:[(-a,z) for a,z in P[::-1]]                                                              # [N,S,F] maan met ronde schouders, hoorns met een blad, juk met drie knoppen, drie snaren
buit=glad([(0,0),(150,18),(290,95),(385,215),(432,345),(425,425),(375,475),(318,470),(296,505),(330,560),(318,610),(286,650),(284,730),(300,830),(330,930),(372,1012)]); bin_=glad([(372,1012),(300,935),(248,840),(220,740),(200,640),(172,540),(150,488),(172,462),(206,410),(208,350),(180,285),(110,243),(0,232)])
ly=Polygon([(x,z) for x,z in buit+bin_+sp(bin_)[1:]+sp(buit)[1:]]).buffer(0)
juk=shapely.LineString([(x,815-95*(x/250)**2) for x in np.linspace(-250,250,21)]).buffer(21,cap_style=2); blad=uu([Polygon(glad([(f*300,590),(f*380,640),(f*440,735),(f*410,650),(f*455,640),(f*385,600),(f*305,555)])) for f in(-1,1)])
snaar=uu([shapely.LineString([(f*132,800),(f*84,215)]).buffer(9) for f in(-1,0,1)]); L3=lambda Q,d,y:Part.makeCompound([vp(Q,d,y)]).translated(V(0,0,LZ0))
kz('lier',_tr(comp([L3(ly,84,-42),L3(juk,60,-30),L3(blad,30,-15),L3(snaar,20,-10),L3(sbox(-155,140,155,166),112,-56)]+[draai([(0,LZ0+780),(16,LZ0+780),(16,LZ0+860),(42,LZ0+868),(42,LZ0+884),(20,LZ0+896),(20,LZ0+930),(30,LZ0+943),(37,LZ0+968),(39,LZ0+995),(35,LZ0+1022),(25,LZ0+1044),(12,LZ0+1054),(0,LZ0+1056)]).translated(V(f*132,0,0)) for f in(-1,0,1)]+[Part.makeSphere(20,V(f*84,s*44,LZ0+80)) for f in(-1,0,1) for s in(-1,1)]+[Part.makeCylinder(40,104,V(f*350,-52,LZ0+390),V(0,1,0)) for f in(-1,1)]),aan_(0)),'loodwit','Bekroning')
# ---------------------------------------------------------------- emaillen lampen [F]
kr_('lamp',comp([buis((0,0,4740),(0,0,5030),9),draai([(40,4760),(52,4700),(80,4660),(205,4590),(212,4578),(200,4578),(60,4640)])]),[aan_(a,2900) for a in VAK],'ijzer','Lampen'); kr_('lamp - bol',Part.makeSphere(48,V(0,0,4610)),[aan_(a,2900) for a in VAK],'lamp','Lampen')
