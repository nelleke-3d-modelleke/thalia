"""Sociëteit en concertzaal Thalia, Parade, Bergen op Zoom (C.P. van Genk, 1883; gesloopt in de jaren zestig) - FreeCAD-model van de buitenkant in de staat van 1962.
Assen: x langs de voorgevel (naar rechts gezien vanuit de tuin), y het gebouw in, z omhoog; x = 0 hart van de grote boog, y = 0 voorvlak van de torens, z = 0 straat. mm.
[T] = plattegrond uit het bouwdossier, 1882, schaal 1:100: breedten, dieptes en de hele achterkant,
[F] = gemeten in de RCE-foto van 1962 (camera teruggerekend), [P] = prentbriefkaart 1900, [A] = aangenomen,
[B] = beeldbank West-Brabants Archief: STHA054 (ca. 1885), 1902, STHA046 (1917), STHA030 en STHA051 (sloop, 1963); camera's samen teruggerekend op de voorgevel;
RPRA002 (1901, vanaf de kerktoren): zaaldak, hoge zijmuur, topgevel achter.
Let op: het script tekent in de maten van voor de plattegrond; helemaal onderaan gaat alles x SCH (breedte en diepte, [T]) en x SCH*KZ (hoogte, [F,B]). pm() rekent plattegrondmaten (m) om."""
import os; ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__))); NAAM='Thalia'
S_=os.path.dirname(os.path.abspath(__file__))
for f_ in('gereedschap.py','bekleding.py','beelden.py'): exec(open(S_+'/'+f_).read())
import shapely.affinity
ln=shapely.LineString; uu=shapely.union_all; tr2=shapely.affinity.translate
G1,G2,G3,G4,G5,G6='1 Middendeel','2 Vleugels','3 Grote zaal','4 Daken','5 Bordes en terras','6 Straatmeubilair'
TINT['bak']=['kerk0','kerk1','kerk2']; TINT['rood']=['kerk3','kerk4','kerk5']; STEEN['bak']=(186,186,8,7); STEEN['rood']=(186,186,8,6); TINT['ruit']=['lei0','lei1','lei2']; STEEN['ruit']=(292,292,8,8)
RB=lambda s:[(-1200+i*52.,-1200+(i+1)*52.,s) for i in range(620)]; DAKRIJ['ruit']=[(-80000+i*292.,-80000+(i+1)*292.,'ruit') for i in range(550)]
_bk=bekleed
def bekleed(as_,P,rijen,groep):                   # leien in ruitverband: zelfde bekleding, 45 graden gedraaid
    if rijen and rijen[0][2]=='ruit':
        o,u,v,n=as_; k=math.sqrt(.5); return _bk((o,u*k+v*k,v*k-u*k,n),shapely.affinity.rotate(P,-45,origin=(0,0)),rijen,groep)
    return _bk(as_,P,rijen,groep)
SCH,KZT=1.1305,1.05; pm=lambda v:v*1000/SCH          # [T] torens samen 14,83 m, vleugelramen op 9,56 / 13,9 / 18,2 m; KZT: hoogten t.o.v. breedten [F,B] +-3%
AS=lambda y,x=0:(V(x,y,0),V(1,0,0),V(0,0,1),V(0,-1,0))              # vlak naar de tuin op diepte y
# ---------------------------------------------------------------- hoofdmaten [F]
W,BR,O,YP,LO,YA=6560,3810,3300,80,3600,2433      # buitenkant torens, binnenkant torens, halve boog, terugsprong boogvlak, halve loggia, achterwand loggia
TB=2800; KX=3310; ZS,ZB,ZF,ZI,ZK=1040,3970,7020,7400,10530   # diepte torens; sokkel, balkonvloer, friesband, impost, kroonlijst
C=5167; HEL=.645; NOKZ=12700; dakz=lambda x:NOKZ-HEL*abs(x)
S,XW,ZT,ZW=2433,18340,810,6840; AX=(8509,12293,16117); R_=1190; WD=pm(8.75); HB,HD=pm(9.72),pm(31.3); YZ=5900   # [T] vleugels 8,75 m diep, zaal met gangen 19,44 m breed tot 31,3 m; YZ = waar het zaaldak zich over de gangen verbreedt [B] +-1 m; vleugelvlak, uiteinde, terras, goot, boogassen, straal; 
SP=App.Matrix(-1,0,0,0, 0,1,0,0, 0,0,1,0, 0,0,0,1)
def spiegel(s): return s.mirror(V(0,0,0),V(1,0,0))
def paar(s): return comp([s,spiegel(s)])
def plan(P,z0,z1): return comp([Part.Face([Part.makePolygon([V(x,y,z0) for x,y in q.coords]) for q in[g.exterior]+list(g.interiors)]).extrude(V(0,0,z1-z0)) for g in getattr(P,'geoms',[P]) if g.geom_type=='Polygon' and g.area>50])
def lijst(Q,lagen,keep=None):
    """geprofileerde lijst rond plattegrond Q: lagen (z0,z1,uitstek); keep = gebied waar hij zichtbaar is"""
    r=[]
    for z0,z1,e in lagen:
        P=Q.buffer(e,join_style=2).difference(Q.buffer(-30,join_style=2)); r.append(plan(P.intersection(keep) if keep is not None else P,z0,z1))
    return comp(r)
def rond(x,z,r,n=64): return shapely.Point(x,z).buffer(r,quad_segs=n//4)
def rb(x,r,z0,zs): return sbox(x-r,z0,x+r,zs).union(rond(x,zs,r).intersection(sbox(x-r-1,zs-1,x+r+1,zs+r+9)))      # rondboogopening
def boogring(x,zs,r0,r1,y0,y1,a0=0,a1=180): return pp(rond(x,zs,r1).difference(rond(x,zs,r0)).intersection(sbox(x-r1-9,zs,x+r1+9,zs+r1+9)),y0,y1)
KR=lambda z:[(z-60,z,40),(z,z+40,75),(z+40,z+130,60)]          # kleine lijst
# ---------------------------------------------------------------- blad, lauwertak, krans
def blad(p,a,L,w,h,til=0.):
    """gewelfd blad in het gevelvlak: voet p=(x,z), richting a (rad); driehoeken, buiten = -y"""
    c,s=math.cos(a),math.sin(a); f=lambda u,v,y:(p[0]+u*c-v*s,-y-til,p[1]+u*s+v*c); m=[(0,0),(.10,.24),(.27,.43),(.48,.5),(.68,.42),(.87,.21),(1,0)]; t=[]; q=[f(L*u,w*v,h*.25) for u,v in m]; r=[f(L*u,-w*v,h*.25) for u,v in m]; n=[f(L*u,0,h*(.5+.9*math.sin(math.pi*u))) for u,_ in m]
    for i in range(6): t+=[(q[i+1],q[i],n[i]),(q[i+1],n[i],n[i+1]),(r[i],r[i+1],n[i]),(r[i+1],n[i+1],n[i])]
    lo=[(x,til*0+12,z) for x,_,z in q]; lr=[(x,12,z) for x,_,z in r]
    for i in range(6): t+=[(q[i],q[i+1],lo[i+1]),(q[i],lo[i+1],lo[i]),(r[i+1],r[i],lr[i]),(r[i+1],lr[i],lr[i+1])]
    return t
def tak(p0,a0,L,krom,n,bl=210,bw=80,h=38):       # lauwertak: gebogen steel met bladparen
    t=[]; x,z=p0; a=a0; st=L/n
    for i in range(n):
        k=1-.35*i/n
        for e in(-1,1): t+=blad((x,z),a+e*.62,bl*k,bw*k,h,8*(i%3))
        nx,nz=x+st*math.cos(a),z+st*math.sin(a); t+=blad((x,z),a,st*1.15,34,26); x,z=nx,nz; a+=krom/n
    return t+blad((x,z),a,bl*.8,bw*.8,h)
def spm(t): return [tuple((-x,y,z) for x,y,z in q[::-1]) for q in t]
def bolk(c,r,k=(1,1,1)):                          # bolletje als driehoeken
    u=np.linspace(0,2*np.pi,11); v=np.linspace(-np.pi/2,np.pi/2,7); P=lambda a,b:(c[0]+r*k[0]*math.cos(b)*math.cos(a),c[1]+r*k[1]*math.cos(b)*math.sin(a),c[2]+r*k[2]*math.sin(b)); t=[]
    for i in range(10):
        for j in range(6): t+=[(P(u[i],v[j]),P(u[i+1],v[j]),P(u[i+1],v[j+1])),(P(u[i],v[j]),P(u[i+1],v[j+1]),P(u[i],v[j+1]))]
    return t
def konsole(b,h,d):
    """voluutconsole: bovenkant z=0, voorkant -y; boven diep, onder smal, met rollen, middenrib en druppel"""
    p=[(0,0),(-d,0),(-d*1.02,-h*.10),(-d*.94,-h*.24),(-d*.70,-h*.33),(-d*.52,-h*.45),(-d*.46,-h*.62),(-d*.50,-h*.74),(-d*.42,-h*.86),(-d*.24,-h*.92),(0,-h*.95)]
    q=[profiel(p,-b*.42,b*.42),box(-b*.56,b*.56,-d*1.1,0,0,h*.05)]
    for y,z,r in((-d*.80,-h*.15,h*.125),(-d*.36,-h*.77,h*.095)): c=Part.makeCylinder(r,b,V(-b/2,y,z),V(1,0,0)); q+=[c]+[Part.makeCylinder(r*.45,b+24,V(-b/2-12,y,z),V(1,0,0))]
    q+=[box(-b*.10,b*.10,-d*.60-10,-d*.3,-h*.66,-h*.36)]+[box(-b*.30,b*.30,-d*.56-6*i,-d*.3,-h*(.40+.07*i)-10,-h*(.40+.07*i)+12) for i in range(4)]+[Part.makeSphere(b*.17,V(0,-d*.16,-h*1.0)),Part.makeSphere(b*.11,V(0,-d*.12,-h*1.09))]
    return comp(q)
# ================================================================ 1. middendeel
for_=lambda e,x:e*x
# torens: romp, rustica, sokkel
T1=sbox(BR,0,W,TB); TT=T1.union(shapely.affinity.scale(T1,-1,1,origin=(0,0)))
CV=lambda c:sbox(c-425,20,c+425,380).union(rond(c,-220,720).intersection(sbox(c-425,370,c+425,700)))     # kelderraam met segmentboog
F1=sbox(BR,0,W,ZK-350); gat=uu([sbox(C-540,ZB+20,C+540,6860),CV(C)])
TV=(pm(.97),pm(2.26),1450,3050)                    # [T] plaats en breedte, [F,B] hoogte: smal venster in de zijkant van de toren, onder de luifel (y0,y1,z0,z1)
romp=comp([pp(F1.difference(gat),0,350),box(BR+20,W,350,TB,0,ZK-350).cut(box(W-300,W+9,*TV))])
zet('Torens - romp',paar(romp),G1+'/Torens','stuc')
zet('Torens - aansluiting fronton',paar(comp([(lambda q:pp(q,YP,TB))(Polygon([(KX,dakz(KX)-380),(BR,dakz(BR)-380),(BR,ZK-60),(KX,ZK-60)]))])),G1+'/Torens','stuc')
zet('Torens - sokkel',comp([paar(comp([pp(sbox(BR,0,W+70,ZS-90).difference(CV(C)),-70,0),box(W,W+70,0,S,0,ZS-90),profiel([(-70,ZS-90),(-70,ZS-60),(-28,ZS-10),(0,ZS-10),(0,ZS-90)],BR,W+20),box(W,W+30,0,S,ZS-90,ZS-30)]))]),G1+'/Torens','stuc2')
q=[]; z=ZS-10; blok=(ZB-160-(ZS-10))/7
for i in range(7):
    for P in[sbox(BR,z+7,W+26,z+blok-7).difference(uu([sbox(C-500,1420,C+500,2600),rond(C,2470,590)]))]: q.append(pp(P,-26,0))
    q.append(box(W,W+26,0,S,z+7,z+blok-7).cut(box(W-9,W+99,TV[0]-60,TV[1]+60,TV[2]-90,TV[3]+60))); z+=blok
zet('Torens - rustica',paar(comp(q)),G1+'/Torens','stuc')
q=[]; z=ZB+20; bh=(ZF-z)/7                         # hoekblokken langs de balkonvensters
for i in range(7): q+=[pp(sbox(BR-10,z+7,BR+110,z+bh-7),-14,0)]; z+=bh      # [F] voegen alleen op de binnenste pijler, niet op de buitenhoek
zet('Torens - hoekblokken',paar(comp(q)),G1+'/Torens','stuc2')
_t=lambda a,b,y0,y1,z0,z1:box(W+a,W+b,y0,y1,z0,z1)
zet('Zijvenster torens - kozijn',paar(_t(-190,-110,*TV).cut([_t(-250,0,TV[0]+70,TV[1]-70,TV[2]+80,2450),_t(-250,0,TV[0]+70,TV[1]-70,2520,TV[3]-70)])),G1+'/Vensters torens','houtdonker'); zet('Zijvenster torens - glas',paar(_t(-155,-151,TV[0]+50,TV[1]-50,TV[2]+50,TV[3]-50)),G1+'/Vensters torens','glas'); zet('Zijvenster torens - kamer',paar(_t(-298,-292,*TV)),G1+'/Vensters torens','nacht'); zet('Zijvenster torens - dorpel',paar(_t(-110,95,TV[0]-90,TV[1]+90,TV[2]-85,TV[2])),G1+'/Vensters torens','hardsteen')
zijv=[]                                            # zijkant: verdiept paneel en rond venster
zijv+=[comp([box(W,W+26,270,S-420,4480,6700).cut(box(W-5,W+40,350,S-500,4560,6620))]),box(W,W+40,300,S,ZI+130,ZI+170)]
zet('Torens - zijpanelen',paar(comp(zijv)),G1+'/Torens','stuc2')
keep=sbox(BR-60,-900,W+900,TB+900); keepS=keep.union(shapely.affinity.scale(keep,-1,1,origin=(0,0)))
zet('Torens - balkonlijst',lijst(TT,[(3800,3850,75),(3850,4060,45),(4060,4085,25)],keepS),G1+'/Lijsten','stuc2')
MID=sbox(-BR,YP,BR,TB); 
zet('Friesband en impostlijst',lijst(TT,[(ZF-40,ZF,30),(ZF,ZF+30,60),(ZF+30,ZF+300,18),(ZF+300,ZF+340,60),(ZF+340,ZF+390,110),(ZF+390,ZF+430,80)],keepS),G1+'/Lijsten','stuc2')
# medaillon, plaquette, paneel, vensteromlijsting
def ringen_(x,z,m): return comp([pp(rond(x,z,b).difference(rond(x,z,a)),y,0) for a,b,y in m])
MZ=8330                                            # [F] ring binnen 0,42 en buiten 0,68; palm- en lauwerbladeren waaieren onderaan naar beide kanten uit
def md_(cx): return comp([pp(rond(cx,MZ,425),-8,0),ringen_(cx,MZ,[(420,470,-70),(470,540,-105),(540,610,-85),(610,680,-50)]),pp(Polygon([(cx-200,7600),(cx+200,7600),(cx+250,7760),(cx+150,7800),(cx-150,7800),(cx-250,7760)]),-125,0),Part.makeSphere(62,V(cx,-70,9120))])
def mdb(cx):
    t=[]; rg=np.random.default_rng(4)
    for i,(a,L) in enumerate(((.02,640),(.20,740),(.40,830),(.60,860),(.80,880),(.98,900),(1.14,860))):      # veren van de waaier, van liggend naar steil
        p=(cx+330+40*(i%2),7650+18*i); n=6
        for k in range(n):
            u=(k+.6)/n; q=(p[0]+L*u*math.cos(a)*.86,p[1]+L*u*math.sin(a)); b=250*(1-.35*u)
            for e_ in(-1,1): t+=blad(q,a+e_*(.55-.2*u),b,58,46,10*((i+k)%3))
        t+=blad((p[0]+L*.80*math.cos(a)*.86,p[1]+L*.80*math.sin(a)),a,230,56,46,14)
    for a,L,w in((1.45,250,120),(1.05,270,115),(.62,270,110),(.2,270,100)): t+=blad((cx+20,8950),a,L,w,60,30)      # kuif
    for k in range(4): t+=blad((cx+190+75*k,8905-70*k),-.55-.12*k,190,70,45,24)
    return t+[tuple((2*cx-x,y,z) for x,y,z in q[::-1]) for q in t]
zet('Medaillon - omlijsting',paar(md_(C)),G1+'/Ornament','stuc2'); tm=mdb(C); mesh('Medaillon - lauwertakken',tm+spm(tm),G1+'/Ornament','stuc2')
ZM=App.Matrix(0,-1,0,W, 1,0,0,0, 0,0,1,0, 0,0,0,1); ZC=1330       # [F] op de zijkant van de toren alleen een kale ring, zonder bladeren, voet of borstbeeld
zet('Ronde omlijsting zijkant toren',paar(_tr(comp([pp(rond(ZC,8170,360),-8,0),ringen_(ZC,8170,[(355,395,-60),(395,455,-90),(455,515,-72),(515,565,-42)])]),ZM)),G1+'/Ornament','stuc2')
def buste(e):
    d=[('k',(0,-30,40),(0,-20,250),165,105),('k',(-170,-20,190),(170,-20,190),95,95),('k',(0,-30,300),(5*e,-45,400),62,58),('e',(12*e,-70,520),(92,104,122)),('e',(-10*e,-20,560),(112,96,112)),('e',(52*e,-158,505),(20,30,26)),('e',(-60*e,-40,470),(56,58,80)),('e',(38*e,-105,420),(56,56,44)),('k',(-120,-90,230),(90,-120,100),40,46),('k',(60,-90,300),(-40,-130,120),34,40)]
    return vloei(d,[('k',(35*e,-172,548),(70*e,-165,548),10,8),('k',(-70,-160,120),(20,-140,280),12,10)],k=24,st=12)
for e,nm in((-1,'links'),(1,'rechts')): t=buste(-e)*np.array([.88,.8,.88],np.float32)+np.array([e*C,30,8010],np.float32); mesh('Medaillon - borstbeeld '+nm,t,G1+'/Ornament','beeldsteen')
pq=lambda:comp([pp(sbox(C-480,1470,C+480,2600).union(rond(C,2420,520).intersection(sbox(C-480,2590,C+480,3100))),-52,0),pp(rond(C,2420,617).difference(rond(C,2420,500)).intersection(sbox(C-590,2620,C+590,3400)),-130,0),box(C-600,C-470,-130,0,2570,2640),box(C+470,C+600,-130,0,2570,2640),pp(Polygon([(C-75,2830),(C+75,2830),(C+110,3100),(C-110,3100)]),-170,0),box(C-500,C+500,-80,0,1430,1480),Part.makeSphere(70,V(C,-50,1390))]+[box(C-330,C+330,-60,-50,z_,z_+16) for z_ in range(1650,2450,130)])
zet('Plaquettes',paar(pq()),G1+'/Ornament','stuc2')
pn=lambda x0,x1,z0,z1,y=0:comp([pp(sbox(x0,z0,x1,z1).difference(sbox(x0+45,z0+45,x1-45,z1-45)),y-30,y),pp(sbox(x0+75,z0+75,x1-75,z1-75),y-16,y)])
zet('Panelen onder de kroonlijst',comp([paar(pn(C-960,C+960,9300,9980)),paar(box(KX+380,W+14,-40,0,9215,9290))]+[paar(pn(a,b,6030,6330,S)) for a,b in((6850,9720),(10640,13360),(14290,17120))]),G1+'/Ornament','stuc2')
om=comp([pp(sbox(C-760,ZB+20,C+760,6980).difference(sbox(C-540,ZB,C+540,6860)),-45,0),pp(sbox(C-640,ZB+20,C+640,6930).difference(sbox(C-540,ZB,C+540,6860)),-75,0)]); zet('Balkonvensters - omlijsting',paar(om),G1+'/Vensters torens','stuc2')
M_=lambda x,y,z:schuif(x,y,z)
kl=[M_(e*C+f*800,-20,6960) for e in(-1,1) for f in(-1,1)]; reeks('Consoles balkonvensters',konsole(180,760,150),kl,G1+'/Ornament','stuc2')
reeks('Consoles onder balkon',konsole(290,800,360),[M_(e*C+f*745,0,3840) for e in(-1,1) for f in(-1,1)],G1+'/Balkons','stuc2')
reeks('Consoles onder kroonlijst',konsole(280,1200,330),[M_(e*C+f*1165,0,10260) for e in(-1,1) for f in(-1,1)],G1+'/Ornament','stuc2')
reeks('Rozet',comp([Part.makeSphere(46,V(0,0,0)).common(box(-60,60,-60,0,-60,60))]+[Part.makeSphere(24,V(46*math.cos(a),-8,46*math.sin(a))) for a in np.arange(6)*math.pi/3]),[M_(e*C+i*330,-18,7185) for e in(-1,1) for i in range(-2,3)]+[M_(x+i*290,YA-68,7185) for x in(-2630,0,2630) for i in(-1,0,1)],G1+'/Ornament','stuc2')
zet('Friesband - parelsnoer',comp([buis((e*C-660,-22,7185),(e*C+660,-22,7185),11) for e in(-1,1)]+[buis((x-300,YA-72,7185),(x+300,YA-72,7185),11) for x in(-2630,0,2630)]),G1+'/Ornament','stuc2')
# ramen torens: hoog venster met siersmeedwerk
q=[box(C-540,C+540,150,230,ZB+20,6860).cut([box(C-460,C-28,100,300,ZB+100,6000),box(C+28,C+460,100,300,ZB+100,6000),box(C-460,C+460,100,300,6090,6780)])]; zet('Torenvensters - kozijn',paar(comp(q)),G1+'/Vensters torens','houtdonker'); zet('Torenvensters - glas',paar(box(C-500,C+500,185,188,ZB+60,6820)),G1+'/Vensters torens','glas'); zet('Torenvensters - kamer',paar(box(C-540,C+540,342,349,ZB+20,6860)),G1+'/Vensters torens','nacht')
def krul(x,z,r,a0,a1,y=0,d=5,n=8): return [buis((x+r*math.cos(a0+(a1-a0)*i/n),y,z+r*math.sin(a0+(a1-a0)*i/n)),(x+r*math.cos(a0+(a1-a0)*(i+1)/n),y,z+r*math.sin(a0+(a1-a0)*(i+1)/n)),d) for i in range(n)]
ro=[box(C-520+i*80-4,C-520+i*80+4,92,100,ZB+20,6840) for i in range(14)]+[box(C-530,C+530,90,98,z_-4,z_+4) for z_ in np.arange(ZB+140,6750,150)]; zet('Torenvensters - rooster',paar(comp(ro)),G1+'/Vensters torens','ijzer')
reeks('Torenvensters - sierkrul',comp(sum([krul(e*120,f*150,115,(math.pi if e>0 else 0),(math.pi if e>0 else 0)+e*f*4.6,0,7) for e in(-1,1) for f in(-1,1)],[])+[Part.makeSphere(26,V(0,0,0))]),[M_(e*C,86,z_) for e in(-1,1) for z_ in(4700,5450,6200)],G1+'/Vensters torens','ijzer')
zet('Kelderramen - luiken',paar(comp([pp(CV(C).buffer(-12),90,130)]+[box(C-6+i*140,C+6+i*140,80,92,40,470) for i in(-2,-1,0,1,2)])),G1+'/Torens','stuc')
# boogvlak met archivolt
rake=Polygon([(-BR,0),(BR,0),(BR,dakz(BR)-380),(0,dakz(0)-380),(-BR,dakz(BR)-380)]); ZP=7140; opn=rb(0,O,-10,ZP); achter=rb(0,LO,-10,ZP)
zet('Boogvlak',comp([pp(rake.difference(opn),YP,YP+450),pp(rake.difference(achter),YP+450,YA+300)]),G1+'/Loggia','stuc')
zet('Boogvlak - archivolt',comp([boogring(0,ZP,a,b,YP-y,YP) for a,b,y in((O,O+80,40),(O+80,O+115,75),(O+115,O+295,55),(O+295,O+350,95),(O+350,O+425,125),(O+425,O+460,70))]),G1+'/Loggia','stuc2')
q=[]; z=ZS-10; zz=[(ZS-10+blok*i,ZS-10+blok*(i+1)) for i in range(7)]; z1=ZB+20; zz+=[(z1+bh*i,z1+bh*(i+1)) for i in range(7)]
for a,b in zz: q.append(paar(pp(sbox(O,a+7,BR-12,b-7),YP-24,YP))); q.append(paar(box(O-22,O,YP-24,YP+450,a+7,b-7)))
zet('Boogvlak - rustica pijlers',comp(q),G1+'/Loggia','stuc'); zet('Boogvlak - sokkel pijlers',paar(comp([box(O-60,BR,YP-60,YP+450,0,ZS-90),box(O-30,BR,YP-30,YP+450,ZS-90,ZS-30)])),G1+'/Loggia','stuc2')
zet('Boogvlak - impost',paar(comp([box(O-e,BR,YP-e,YA,a,b) for a,b,e in((ZF-40,ZF,30),(ZF,ZF+30,55),(ZF+30,ZF+300,14),(ZF+300,ZF+340,50),(ZF+340,ZF+390,90),(ZF+390,ZF+430,60))])),G1+'/Loggia','stuc2')
# [F,B] klein ovaal onder de nok, daaronder een driehoek van bladwerk op de boog tot x = 1,25 m; sluitsteen tot z 10910
t=[]; ov=(0,11760)
for i in range(9): a=math.pi*(i/8); t+=blad((ov[0]+130*math.cos(a),ov[1]+110*math.sin(a)),a,130,75,55,12)
for h,w_ in((10960,230),(11130,210),(11300,180),(11450,140)): t+=blad((0,h),math.pi/2,240,w_*.6,80,25)+spm(blad((30,h),.75,260,w_*.55,75,12))+blad((30,h),.75,260,w_*.55,75,12)      # middenrank
rk_=[]
for rij,(n,h0,L) in enumerate(((13,60,300),(9,270,280),(6,460,250),(3,620,220))):
    for i in range(n):
        a=math.pi/2-.055-.0205*i-.012*rij; rr=3900+h0*(1-.035*i); p=(rr*math.cos(a),ZP+rr*math.sin(a)); k=1-.03*i
        for e_ in((.95,.25,-.5) if (i+rij)%2 else (1.3,.55,-.15)): rk_+=blad(p,a-math.pi/2+e_,L*k,95*k,70,10*((i+rij)%3))
        if (i+rij)%3==1: rk_+=bolk((p[0]+20,-50,p[1]+60*k),42)
t+=rk_+spm(rk_); t=[tuple((x,y+YP,z) for x,y,z in q) for q in t]; mesh('Boogvlak - bladornament',t,G1+'/Ornament','stuc2')
el=lambda a,b_:shapely.affinity.scale(rond(0,ov[1],100),a/100,b_/100,origin=ov)
zet('Boogvlak - ovaal en sluitsteen',comp([pp(el(185,165),YP-60,YP),pp(el(185,165).difference(el(140,122)),YP-100,YP-60),pp(el(95,80),YP-90,YP-60),pp(Polygon([(-150,10440),(150,10440),(195,10850),(-195,10850)]),YP-190,YP),box(-215,215,YP-215,YP,10850,10910)]),G1+'/Ornament','stuc2')
# loggia: baksteen met speklagen
B0=[(4680,4855),(5430,5605),(6190,6365)]; B1=[(7440,7640),(8060,8260),(8650,8860),(9240,9440)]; bnd=uu([sbox(-9e3,a,9e3,b) for a,b in B0]+[sbox(-2100,a,2100,b) for a,b in B1]); VX=(-2630,0,2630)      # [F] drie speklagen onder; boven tussen de ramen ook (bovenste alleen op STHA036, 1910)
OP=[sbox(x-620,ZB,x+620,6800) for x in VX]; FR=[sbox(x-810,ZB,x+810,7000) for x in VX]
bovenraam=rond(0,7360,3240).intersection(sbox(-3300,ZI+60,3300,11000)); vak=[sbox(-3300,0,-1980,12000),sbox(-655,0,655,12000),sbox(1980,0,3300,12000)]; BV=[bovenraam.intersection(v) for v in vak]
BG_=[rb(x,720,300,2500) for x in(-2050,0,2050)]
aw=achter.intersection(sbox(-4e3,0,4e3,12e3)); wand_=aw.difference(uu(OP+BV+BG_)); zet('Loggia - achterwand',pp(wand_,YA,YA+350),G1+'/Loggia','bakvoeg')
hoog=aw.intersection(sbox(-4e3,ZB,4e3,12e3)).difference(uu(FR+[b.buffer(210,join_style=2) for b in BV])).difference(sbox(-4e3,ZF-40,4e3,ZI+30)); bekleed(AS(YA),hoog.difference(bnd),RB('rood'),G1+'/Loggia')
zet('Loggia - speklagen',comp([pp(hoog.intersection(bnd),YA-14,YA+5)]+[paar(box(LO-14,LO+5,YP+450,YA,a,b)) for a,b in B0]),G1+'/Loggia','stuc2')
zij=sbox(YP+450,ZB,YA,ZF-40).difference(uu([sbox(0,a,9e3,b) for a,b in B0]))
bekleed((V(-LO,0,0),V(0,1,0),V(0,0,1),V(1,0,0)),zij,RB('rood'),G1+'/Loggia'); bekleed((V(LO,0,0),V(0,-1,0),V(0,0,1),V(-1,0,0)),shapely.affinity.scale(zij,-1,1,origin=(0,0)),RB('rood'),G1+'/Loggia')
nf=36
for i in range(nf):                                # gemetseld gewelf in 36 stroken
    a0,a1=math.pi*i/nf,math.pi*(i+1)/nf; p0,p1=V(LO*math.cos(a0),YP+450,ZP+LO*math.sin(a0)),V(LO*math.cos(a1),YP+450,ZP+LO*math.sin(a1)); v=(p1-p0); L=v.Length; v.normalize(); n=V(-math.cos((a0+a1)/2),0,-math.sin((a0+a1)/2)); u=V(0,1,0)
    if u.cross(v).dot(n)<0: u=V(0,-1,0); P=sbox(-(YA-YP-450),0,0,L)
    else: P=sbox(0,0,YA-YP-450,L)
    bekleed((p0,u,v,n),P,[(k*L/5,(k+1)*L/5,'rood') for k in range(5)],G1+'/Loggia')
zet('Loggia - lijst achterwand',comp([box(-LO,LO,YA-e,YA+5,a,b) for a,b,e in((ZF-40,ZF,30),(ZF,ZF+30,55),(ZF+30,ZF+300,14),(ZF+300,ZF+340,60),(ZF+340,ZF+390,95),(ZF+390,ZF+430,50))]+[box(x-800,x+800,YA-50,YA,ZF+30,ZF+300) for x in VX]),G1+'/Loggia','stuc2')
zet('Loggia - vensteromlijsting',comp([pp(f.intersection(sbox(-LO,0,LO,2e4)).difference(o),YA-60,YA+5) for f,o in zip(FR,OP)]+[pp(o.buffer(60,join_style=2).intersection(sbox(-LO,ZB,LO,2e4)).difference(o),YA-90,YA) for o in OP]+[pp(b.buffer(e,join_style=2).difference(b).intersection(sbox(-LO,ZI+60,LO,2e4)).intersection(aw),YA-y,YA+5) for b in BV for e,y in((210,45),(140,70),(60,95))]),G1+'/Loggia','stuc2')
reeks('Loggia - consoles',konsole(170,720,130),[M_(x+f*790,YA-20,6960) for x in VX for f in(-1,1) if abs(x+f*790)<LO-90],G1+'/Loggia','stuc2')
def deurraam(x): return box(x-620,x+620,YA+110,YA+190,ZB,6800).cut([box(a,b,YA,YA+400,c,d) for a,b,c,d in((x-520,x-60,ZB+520,6000),(x+60,x+520,ZB+520,6000),(x-520,x+520,6120,6710))]).fuse([box(x-450,x-85,YA+96,YA+112,ZB+130,ZB+440),box(x+85,x+450,YA+96,YA+112,ZB+130,ZB+440)])
zet('Loggia - balkondeuren',comp([deurraam(x) for x in VX]),G1+'/Loggia','houtdonker'); zet('Loggia - bovenramen',comp([pp(b.difference(b.buffer(-85,join_style=2)),YA+110,YA+190) for b in BV]+[pp(b.intersection(uu([sbox(-4e3,8860,4e3,8920)]+[sbox(x-25,0,x+25,2e4) for x in(-2500,2500)])),YA+120,YA+180) for b in BV]),G1+'/Loggia','houtdonker')
mr=lambda a,b:rond(0,7925,a).difference(rond(0,7925,b)) if b else rond(0,7925,a)
mkrul=lambda e:rond(e*500,7560,105)
zet('Loggia - rond medaillon',comp([pp(mr(535,0),YA+20,YA+105),pp(mr(535,480),YA-35,YA+25),pp(mr(480,415),YA-75,YA+25),pp(mr(415,385),YA-20,YA+25),pp(mr(300,270),YA+8,YA+25),box(-655,655,YA-55,YA+105,7440,7480),pp(Polygon([(-600,7480),(600,7480),(600,7560),(440,7720),(-440,7720),(-600,7560)]).difference(rond(0,7925,415)),YA-25,YA+100)]+[pp(mkrul(e),YA-60,YA+30) for e in(-1,1)]+[pp(rond(e*500,7560,50),YA-85,YA-55) for e in(-1,1)]),G1+'/Ornament','stuc2')      # [F,B] ronde omlijsting onder in het middelste bovenraam; vulling [A]
zet('Loggia - glas',comp([pp(uu([o.buffer(-40) for o in OP]+[b.buffer(-40) for b in BV]),YA+150,YA+153)]),G1+'/Loggia','glas'); zet('Loggia - kamer erachter',pp(Polygon([(-3580,ZB),(3580,ZB),(3580,9700),(0,12000),(-3580,9700)]),YA+500,YA+506),G1+'/Loggia','nacht')
def gordijn(x0,x1,z0,z1,y): n=max(8,int((x1-x0)/22)); f=lambda i:y+16*math.sin(i*1.9); xs=[x0+(x1-x0)*i/n for i in range(n+1)]; return Part.Face(Part.makePolygon([V(x,f(i),z0) for i,x in enumerate(xs)]+[V(x,f(i)+3,z0) for i,x in reversed(list(enumerate(xs)))]+[V(xs[0],f(0),z0)])).extrude(V(0,0,z1-z0))
zet('Loggia - gordijnen',comp([gordijn(a,b,ZB+100,6100,YA+240) for x in VX for a,b in((x-530,x-50),(x+50,x+530))]),G1+'/Loggia','gordijn')
# begane grond: kolommen, glazen luifelwand, vestibule
zet('Balkonvloer loggia',comp([profiel([(310,3720),(310,3890),(285,3900),(285,3925),(255,3940),(245,3970),(YA,3970),(YA,3720)],-O,O),box(-LO,LO,YP+460,YA,3720,3970)]),G1+'/Ingang','stuc2')      # [F] voorrand ligt 0,3 m terug, tussen de pijlers
kol=comp([box(-115,115,-115,115,0,70),draai([(118,70),(118,95),(100,115),(132,140),(136,160),(128,182),(96,205),(100,250),(112,320),(110,370),(94,450),(72,540),(64,590),(72,615),(72,640),(66,655),(66,700),(80,715),(80,735),(92,745),(92,760),(80,775),(84,1100),(80,1640),(98,1655),(98,1700),(80,1715),(78,2420),(96,2435),(96,2460),(80,2475),(92,2550),(125,2610),(140,2630)]),box(-150,150,-140,150,2630,2690),box(-115,115,-110,330,2690,2855)]+[Part.makeSphere(24,V(132*math.cos(a),132*math.sin(a),2585)) for a in np.arange(8)*math.pi/4])
reeks('IJzeren kolom',kol,[M_(x,205,865) for x in(-1312,1312)],G1+'/Ingang','ijzer')
kv=box(-215,215,-135,135,0,865); kv=kv.makeChamfer(42,[e_ for e_ in kv.Edges if all(abs(v.Z-865)<1 for v in e_.Vertexes)])       # [F] slank blok met afgeschuinde bovenranden, staat op de onderste trede
reeks('Kolomvoet',kv,[M_(x,205,0) for x in(-1312,1312)],G1+'/Ingang','hardsteen')
# [F] bovenlicht in het vlak van de kolommen; middenvak vijf ruiten, zijvakken vier
sch=[box(-O,O,110,440,2440,2500),box(-O,O,90,440,2500,2560),box(-O,O,105,440,2560,2600),box(-O,O,160,240,2600,2650),box(-O,O,160,240,3660,3720)]+[box(e*x-24,e*x+24,165,235,2650,3660) for e in(-1,1) for x in(210,630,1060,1560,1840,2260,2680,3100)]+[paar(box(O-60,O,160,240,2600,3720))]; gls=[box(-O,O,198,201,2620,3690)]
zet('Bovenlichten entree',comp(sch),G1+'/Ingang','houtdonker')
# [F] pui 0,25 m daarachter: dubbele deur, dichte panelen achter de kolommen, vaste ramen opzij
D_=390; gt=[(145,720),(1910,3070)]; pui=[box(-O,O,D_,D_+60,290,2440).cut([box(min(e*a,e*b),max(e*a,e*b),D_-9,D_+99,1020,2210) for e in(-1,1) for a,b in gt])]
for e in(-1,1):
    B_=lambda a,b,y0,y1,c,d:box(min(e*a,e*b),max(e*a,e*b),y0,y1,c,d)
    pui+=[B_(a,b,D_+10,D_+50,1310,1350) for a,b in gt]+[B_(x-14,x+14,D_+12,D_+48,1020,1330) for x in(432,2300,2690)]+[B_(2490,2520,D_+12,D_+48,1340,2210),B_(4,32,D_-22,D_,300,2400),B_(868,905,D_-14,D_,290,2440),B_(1760,1800,D_-14,D_,290,2440),B_(960,1700,D_-14,D_,1080,2330),B_(960,1700,D_-14,D_,400,960)]
    pui+=[B_(a-40,b+40,D_-20,D_,965,1005) for a,b in gt]+[B_(a-20,b+20,D_-14,D_,330,410) for a,b in gt]
    pui+=[pp(sbox(e*x-w,560,e*x+w,930).union(shapely.affinity.scale(rond(e*x,560,w),1,1.25,origin=(e*x,560))),D_-16,D_) for x,w in((290,115),(575,115),(2110,150),(2490,150),(2870,150))]
gls.append(box(-3090,3090,D_+28,D_+31,1000,2230))
zet('Ingangspui',comp(pui),G1+'/Ingang','houtdonker'); zet('Entree - glas',comp(gls),G1+'/Ingang','glas'); zet('Vestibule - vloer',box(-LO,LO,D_+70,YA+300,0,290),G1+'/Ingang','hardsteen')
zet('Vestibule - binnenbogen',comp([boogring(x,2500,720,900,YA-50,YA) for x in(-2050,0,2050)]+[paar(box(e,e+180,YA-50,YA,300,2500)) for e in(720,1150,2770)]),G1+'/Ingang','stuc2'); zet('Vestibule - binnendeuren',comp([pp(rb(x,720,300,2500).difference(uu([rb(x+f*330,230,1300,2450) for f in(-1,1)])),YA+120,YA+180) for x in(-2050,0,2050)]),G1+'/Ingang','houtdonker'); zet('Vestibule - donkere zaal',box(-2900,2900,YA+400,YA+406,300,3400),G1+'/Ingang','nacht')
zet('Stoep entree',comp([box(-O,O,240,D_+75,0,290),box(-O,O,65,240,0,148),box(-O-100,O+100,-150,65,0,40)]),G1+'/Ingang','hardsteen')      # [F] twee treden tussen de pijlers en een lage plaat ervoor
# balkons torens en hekken
bp_=[(3850,3880,300),(3880,3965,345),(3965,3985,375),(3985,4010,395)]; zet('Balkonplaten torens',paar(comp([box(C-1200+(395-e),C+1200-(395-e),-e,0,a,b) for a,b,e in bp_])),G1+'/Balkons','stuc2')      # [F] ondiep: ca. 0,4 m
def hekpaneel(L):
    """[F] paneel: ringen tussen de twee bovenste regels, daaronder een spitse kielboog met twee krullen en een lelie, onderaan een lage strook met spijltjes"""
    m=L/2; bg=lambda p,d=6:[buis((a[0],0,a[1]),(b[0],0,b[1]),d) for a,b in zip(p,p[1:])]; q=[box(0,L,-14,14,655,680),box(0,L,-8,8,540,554),box(0,L,-8,8,118,132),box(0,L,-8,8,20,34)]+[box(x-7,x+7,-7,7,0,660) for x in(0,L)]
    q+=krul(m,604,42,0,2*math.pi,0,6,14)+krul(0,604,30,-math.pi/2,math.pi/2,0,5,6)+krul(L,604,30,math.pi/2,1.5*math.pi,0,5,6)+[buis((x,0,30),(x,0,120),4) for x in(L*.25,L*.5,L*.75)]
    for e in(-1,1):
        q+=bg([(m+e*L*.47,130),(m+e*L*.46,300),(m+e*L*.40,390),(m+e*L*.26,455),(m+e*L*.10,495),(m,540)])
        q+=krul(m+e*L*.24,235,L*.17,(0 if e<0 else math.pi),(0 if e<0 else math.pi)-e*4.7,0,6,12)+krul(m+e*L*.24,255,L*.08,(math.pi if e<0 else 0),(math.pi if e<0 else 0)-e*4.2,0,5,8)+bg([(m+e*L*.07,235),(m+e*L*.05,360),(m,430)],5)+bg([(m,330),(m+e*L*.09,385),(m+e*L*.13,365)],5)
    return comp(q+[buis((m,0,130),(m,0,540),6),Part.makeSphere(17,V(m,0,440)),Part.makeSphere(20,V(m,0,235))])
rot=lambda x,y,z,g:M_(x,y,z)*App.Placement(V(),App.Rotation(V(0,0,1),g)).toMatrix(); PL=[]; n=6; lb=2280/n; RY=-345
for e in(-1,1): PL+=[M_(e*C-1140+i*lb,RY,4005) for i in range(n)]
lh=2*3260/16; reeks('Balkonhek torens',hekpaneel(380),PL,G1+'/Balkons','ijzer'); reeks('Balkonhek torens - zijkant',hekpaneel(-RY),[rot(e*C+f*1140,RY,4005,90) for e in(-1,1) for f in(-1,1)],G1+'/Balkons','ijzer'); reeks('Balkonhek loggia',hekpaneel(lh),[M_(-3260+i*lh,330,ZB) for i in range(16)],G1+'/Balkons','ijzer')
reeks('Balkonhek - stijl',comp([buis((0,0,0),(0,0,690),17),draai([(26,690),(32,715),(14,735),(24,765),(0,800)]),draai([(42,0),(42,30),(20,60)])]),[M_(x,330,ZB) for x in(-3260,-1300,1300,3260)]+[M_(e*C+f*1140,RY,4005) for e in(-1,1) for f in(-1,1)],G1+'/Balkons','ijzer')
zet('Bloembakken',comp([box(-3230+i*1080,-3230+i*1080+1050,370,560,ZB+15,ZB+175) for i in range(6)]),G1+'/Balkons','houtdonker'); t=[]; rg=np.random.default_rng(8)
for i in range(620): x=rg.uniform(-3200,3200); t+=[tuple((a,b+rg.uniform(380,540),c) for a,b,c in q) for q in blad((x,ZB+165),math.pi/2+rg.uniform(-.9,.9),rg.uniform(60,190),rg.uniform(14,30),14)]
mesh('Bloembakken - planten',t,G1+'/Balkons','plant')
reeks('Lampen onder balkon',comp([buis((0,0,40),(0,-60,10),10),Part.makeSphere(38,V(0,-62,-30))]),[M_(x,310,3830) for x in(-2950,-2030,-110,1730,2640)],G1+'/Balkons','ijzer'); zet('Lampekap onder balkon',comp([buis((-190,310,3800),(-190,190,3790),12),Part.makeCone(150,45,75,V(-190,150,3725))]),G1+'/Balkons','stuc2')
# hoofdkroonlijst torens en fronton
HK=[(10060,10120,25),(10120,10170,50),(10170,10250,38),(10250,10275,110),(10275,10385,300),(10385,10420,325),(10420,10480,375),(10480,10530,420),(10530,10550,405)]
kp=sbox(KX,-900,W+900,TB+50); kpS=kp.union(shapely.affinity.scale(kp,-1,1,origin=(0,0))); T2=sbox(KX-150,0,W,TB); T2S=T2.union(shapely.affinity.scale(T2,-1,1,origin=(0,0)))
zet('Kroonlijst torens',lijst(T2S,HK,kpS),G1+'/Lijsten','stuc2')
prf=[(0,-640),(-25,-640),(-50,-580),(-50,-520),(-38,-510),(-38,-390),(-112,-380),(-112,-350),(-300,-335),(-300,-200),(-325,-190),(-325,-155),(-375,-130),(-420,-60),(-420,0),(500,0),(500,-640)]
hoek=math.degrees(math.atan(HEL)); LR=5000; rk=profiel([(y+YP*0,z*.92) for y,z in prf],-200,LR); rk.rotate(V(0,0,0),V(0,1,0),hoek); rk.translate(V(0,0,NOKZ)); rk=rk.common(box(0,KX,-900,YP+600,9e3,14e3)); zet('Fronton - schuine lijst',paar(rk),G1+'/Lijsten','stuc2')
MODI=box(-62,62,-180,0,-95,0); mo=[M_(e*x,-105,10275) for e in(-1,1) for x in np.arange(3560,W+260,300)]+[rot(e*(W+105),y,10275,e*90) for e in(-1,1) for y in np.arange(200,TB,330)]
RK=lambda s,e,dy,dz:M_(e*s*math.cos(math.radians(hoek)),dy,NOKZ-s*math.sin(math.radians(hoek))+dz)*App.Placement(V(),App.Rotation(V(0,1,0),e*hoek)).toMatrix()
mo+=[RK(s,e,-105,-310/math.cos(math.radians(hoek))-10) for e in(-1,1) for s in np.arange(260,3900,300)]
reeks('Modillon',MODI,mo,G1+'/Lijsten','stuc2')
TD=box(-32,32,-52,0,-85,0); td=[M_(e*x,-36,10250) for e in(-1,1) for x in np.arange(3500,W+30,110)]+[rot(e*(W+36),y,10250,e*90) for e in(-1,1) for y in np.arange(0,TB,110)]+[RK(s,e,-36,-365/math.cos(math.radians(hoek))-8) for e in(-1,1) for s in np.arange(120,3950,110)]
reeks('Tandlijst',TD,td,G1+'/Lijsten','stuc2')
zet('Torendaken - zink',paar(box(KX,W+395,-395,TB+80,10545,10575)),G4,'zink')
zet('Fronton - nokbekroning',comp([box(-260,260,-560,420,NOKZ-190,NOKZ+160),box(-200,200,-340,340,NOKZ+160,NOKZ+330),draai([(120,NOKZ+330),(150,NOKZ+420),(70,NOKZ+500),(95,NOKZ+580),(0,NOKZ+760)])]),G1+'/Ornament','stuc2')
log('middendeel')
# ================================================================ 2. vleugels (rechts getekend, links gespiegeld)
VK=1.0165; Wv,XWv,ZTv,AXv,Rv,ZBv,ZWv=W/VK,XW/VK,ZT/VK,[x/VK for x in AX],R_/VK,3970,6730      # [F] vleugelgevel: getekend in het vlak y=S en met VK op maat gebracht
def VS(s): s=s.copy(); s.scale(VK); s.translate(V(0,S*(1-VK),0)); return s
def VM_(m): m=App.Matrix(m); m.A14*=VK; m.A24=m.A24*VK+S*(1-VK); m.A34*=VK; return m
def zetv(n,s,g,k): zet(n,VS(s),g,k)
def reeksv(n,s,l,g,k): s=s.copy(); s.scale(VK); reeks(n,s,[VM_(m) for m in l],g,k)
def meshv(n,t,g,k,l=None):
    t=[tuple((x*VK,y*VK+(0 if l else S*(1-VK)),z*VK) for x,y,z in q) for q in t]; mesh(n,t,g,k,[VM_(m) for m in l]) if l else mesh(n,t,g,k)
DO=[sbox(x-Rv-60,ZTv,x+Rv+60,3480) for x in AXv]; LU=[rond(x,ZBv,Rv).intersection(sbox(0,ZBv,2e4,1e4)) for x in AXv]
front=sbox(Wv,0,XWv,ZWv-350).difference(uu(DO+LU)); zetv('Vleugels - voorgevel',paar(pp(front,S,S+350)),G2+'/Gevel','stuc')
q=[]; zb_=(3700-ZTv-190)/7
for i in range(7):
    z=ZTv+190+zb_*i; P=sbox(Wv,z+7,XWv+20,z+zb_-7).difference(uu([d.buffer(110,join_style=2) for d in DO])); q.append(pp(P,S-22,S))
zetv('Vleugels - rustica',paar(comp(q)),G2+'/Gevel','stuc'); zetv('Vleugels - plint',paar(pp(sbox(Wv,0,XWv+45,ZTv+170).difference(uu([d.buffer(40) for d in DO])),S-45,S)),G2+'/Gevel','stuc2')
VQ=sbox(Wv,S,XWv,S+WD); kw=sbox(Wv,0,XWv+900,S+WD-20); zetv('Vleugels - cordonlijst',paar(lijst(VQ,[(3700,3740,35),(3740,3815,60),(3815,3955,85),(3955,ZBv,60)],kw)),G2+'/Lijsten','stuc2')
zetv('Vleugels - fries en architraaf',paar(comp([lijst(VQ,[(5760,5790,22),(5880,5905,30),(5905,5945,60),(5945,5975,35)],kw)])),G2+'/Lijsten','stuc2')
zetv('Vleugels - kroonlijst',paar(lijst(VQ,[(6330,6370,30),(6370,6450,45),(6450,6475,130),(6475,6570,360),(6570,6600,390),(6600,6660,470),(6660,6730,540),(6730,6748,520)],sbox(Wv,0,XWv+900,S+WD+900))),G2+'/Lijsten','stuc2')
reeksv('Vleugels - modillon',box(-50,50,-210,0,-85,0),[M_(e*x,S-120,6475) for e in(-1,1) for x in np.arange(Wv+180,XWv+330,300)]+[rot(e*(XWv+120),y,6475,e*90) for e in(-1,1) for y in np.arange(S+60,S+WD+200,300)],G2+'/Lijsten','stuc2'); reeksv('Vleugels - tandlijst',box(-28,28,-42,0,-70,0),[M_(e*x,S-42,6445) for e in(-1,1) for x in np.arange(Wv+40,XWv+40,96)]+[rot(e*(XWv+42),y,6445,e*90) for e in(-1,1) for y in np.arange(S,S+WD,96)],G2+'/Lijsten','stuc2')
kx=[6750,10003,10547,13630,14174,17428,17795]; reeksv('Vleugels - consoles',konsole(190,800,280),[M_(e*x,S-10,6475) for e in(-1,1) for x in kx],G2+'/Ornament','stuc2')
zetv('Vleugels - archivolten',paar(comp([boogring(x,ZBv,a,b,S-y,S) for x in AXv for a,b,y in((Rv,Rv+55,35),(Rv+55,Rv+90,70),(Rv+90,Rv+205,50),(Rv+205,Rv+245,85),(Rv+245,Rv+305,120),(Rv+305,Rv+330,60))])),G2+'/Ornament','stuc2')
SS=comp([pp(Polygon([(-85,ZBv+Rv-20),(85,ZBv+Rv-20),(130,ZBv+Rv+360),(-130,ZBv+Rv+360)]),-170,0),box(-165,165,-200,0,ZBv+Rv+360,ZBv+Rv+425)]); reeksv('Vleugels - sluitsteen',SS,[M_(e*x,S,0) for e in(-1,1) for x in AXv],G2+'/Ornament','stuc2')
t=[]                                              # [F] palmet op de sluitsteen, lauwerranken op de rug van de boog
for a,L in((math.pi/2,340),(1.15,340),(.75,330),(.35,300)): t+=blad((0,ZBv+Rv+415),a,L,125,60,24)+(blad((0,ZBv+Rv+415),math.pi-a,L,125,60,24) if a<1.5 else [])
rk_=[]
for i in range(9):
    a=math.pi/2-.10-.040*i; rr=Rv+365-5*i; p=(rr*math.cos(a),ZBv+rr*math.sin(a))
    for e_,L in((.45,190),(-.25,170)): rk_+=blad(p,a-math.pi/2+e_,L*(1-.05*i),52,44,10*(i%2))
t+=rk_+spm(rk_); meshv('Vleugels - palmet sluitsteen',t,G2+'/Ornament','stuc2',[M_(e*x,S-30,0) for e in(-1,1) for x in AXv])
# [F] lier in een U-vormige lauwerkrans, zware takken waaieren bovenaan uit, strik met twee rozetten onderaan
def bundel(p0,a0,L,krom,n,bl,bw,h=48,zij=((.75,1.),(-.75,1.),(.2,.9))):
    t=[]; x,z=p0; a=a0; st=L/n
    for i in range(n):
        k=(1-.25*i/n)*(.8 if i==0 else 1)
        for q,(e_,f_) in enumerate(zij): t+=blad((x,z),a+e_,bl*k*f_,bw*k,h,9*((i+q)%4))
        if i%3==1: t+=bolk((x+40*math.sin(a),-44,z-40*math.cos(a)),24)
        x+=st*math.cos(a); z+=st*math.sin(a); a+=krom/n
    return t+blad((x,z),a,bl*.9,bw*.9,h,12)
u=[]
for i in range(11):
    a=-math.pi/2+.16+i*.215; p=(275*math.cos(a),4800+370*math.sin(a))
    for q,(e_,L) in enumerate(((.42,215),(-.42,200),(0,225))): u+=blad(p,a+math.pi/2+e_,L,62,48,8*((i+q)%4))
u+=bundel((150,5130),.62,760,-.55,7,250,92,54)+bundel((90,5170),1.05,330,-.7,3,240,95,54)
for a_ in(-1.0,-1.45,-1.9): u+=blad((95,4420),a_,170,62,40,10)
u+=bolk((130,-40,4270),62,(1,.6,1))+blad((130,4270),-.5,150,60,36)+blad((130,4270),-2.2,140,55,36); t=u+spm(u)+bolk((0,-34,4420),60)
mk=[M_(e*(a+b)/2,S,0) for e in(-1,1) for a,b in zip(AXv,AXv[1:])]; meshv('Lauwerkrans',t,G2+'/Ornament','stuc2',mk)
lier=comp([box(-105,105,-50,0,4500,4550),box(-70,70,-55,0,4550,4590),box(-120,120,-46,0,4985,5010)]+[buis((-54+i*36,-34,4585),(-54+i*36,-34,4990),6) for i in range(4)]+[buis((e*a,-32,z0),(e*b,-32,z1),20) for e in(-1,1) for (a,z0),(b,z1) in zip([(65,4585),(118,4680),(115,4780),(78,4860),(82,4940),(125,5020)],[(118,4680),(115,4780),(78,4860),(82,4940),(125,5020),(160,5000)])]); reeksv('Lier',lier,mk,G2+'/Ornament','stuc2')
# [F] losse takken aan de vleugeleinden, blad voor blad van de foto overgenomen: dikke steel onderaan steil, bovenaan met de boog mee wegbuigend (voet x,z; punt x,z; breedte)
TS= [(17878, 4521), (17854, 4635), (17815, 4749), (17768, 4872), (17705, 5004), (17634, 5136), (17531, 5229), (17404, 5299)]
TB_= [(17839, 4700, 17625, 4813, 103), (17776, 4856, 17531, 4970, 87), (17737, 4946, 17555, 5042, 79), (17666, 5038, 17451, 5103, 87), (17618, 5145, 17452, 5192, 79), (17555, 5204, 17316, 5262, 79), (17823, 4765, 17894, 4940, 87), (17807, 4790, 17784, 4928, 63), (17729, 5003, 17784, 5138, 71), (17697, 5061, 17737, 5196, 71), (17634, 5160, 17658, 5353, 79), (17603, 5186, 17587, 5308, 63), (17515, 5230, 17468, 5418, 71), (17476, 5256, 17420, 5339, 55), (17412, 5291, 17204, 5332, 87), (17412, 5299, 17252, 5379, 79), (17412, 5307, 17348, 5399, 71)]
t=[]
for i,(xa,za,xb,zb,b_) in enumerate(TB_): t+=blad((xa,za),math.atan2(zb-za,xb-xa),math.hypot(xb-xa,zb-za),b_*1.15,62,8*(i%3))
sp=lambda x:AX[0]-80-(x-AX[2]); t+=[tuple((sp(x),y,z) for x,y,z in q[::-1]) for q in t]; u=[tuple((x,y+S,z) for x,y,z in q) for q in t+spm(t)]; mesh('Lauwertakken vleugeleinden',u,G2+'/Ornament','stuc2')
RS=[56,46,40,34,29,25,21,17]; q=[]
for h_ in(lambda x:x,sp): q+=[buis((h_(a[0]),S-14,a[1]),(h_(b[0]),S-14,b[1]),r_) for a,b,r_ in zip(TS,TS[1:],RS)]+[Part.makeSphere(r_,V(h_(a[0]),S-14,a[1])) for a,r_ in zip(TS[1:],RS)]
zet('Lauwertakken - stelen',paar(comp(q)),G2+'/Ornament','stuc2')
# segmentvormig fronton boven de middelste boog
sg=lambda r0,r1:(rond(AXv[1],4910,r1).difference(rond(AXv[1],4910,r0) if r0 else Polygon())).intersection(sbox(0,ZWv-30,2e4,1e4)); zetv('Vleugels - segmentfronton',paar(comp([pp(sg(0,2290),S-60,S+500),pp(sg(2290,2370),S-240,S+500),pp(sg(2370,2460),S-380,S+500),pp(sg(2460,2560),S-480,S+500)])),G2+'/Ornament','stuc2')
def boogmat(x,zc,r,a,y): return App.Matrix(math.sin(a),0,math.cos(a),x+r*math.cos(a), 0,1,0,y, -math.cos(a),0,math.sin(a),zc+r*math.sin(a), 0,0,0,1)
SA=lambda r,st:np.arange(-int(.655*r/st),int(.655*r/st)+1)*st/r+math.pi/2      # [F,B] blokjes en tandjes lopen met de boog mee; het veld zelf is glad
reeksv('Segmentfronton - modillon',box(-48,48,-150,0,-85,0),[boogmat(e*AXv[1],4910,2290,a,S-60) for e in(-1,1) for a in SA(2290,250)],G2+'/Ornament','stuc2'); reeksv('Segmentfronton - tandlijst',box(-26,26,-42,0,-60,0),[boogmat(e*AXv[1],4910,2195,a,S-60) for e in(-1,1) for a in SA(2195,92)],G2+'/Ornament','stuc2')
# puien en lunetten
def pui4(x,R_=Rv+60):
    w=2*R_; y0=S+150; q=[box(x-R_,x+R_,y0,y0+90,ZTv,3480).cut([box(a,b,y0-9,y0+199,ZTv,3390) for a,b in((x-R_+70,x-R_+420),(x-R_+520,x+R_-520),(x+R_-420,x+R_-70))])]; g=[]
    for a,b in((x-R_+70,x-R_+420),(x-R_+520,x-4),(x+4,x+R_-520),(x+R_-420,x+R_-70)):
        s=95 if b-a>400 else 60; q+=[box(a,b,y0+18,y0+72,ZTv+30,3390).cut(box(a+s,b-s,y0-9,y0+99,ZTv+640,3290)),box(a+s+15,b-s-15,y0+8,y0+20,ZTv+140,ZTv+540),box(a+s+55,b-s-55,y0,y0+20,ZTv+185,ZTv+500)]; g.append(box(a+s-20,b-s+20,y0+44,y0+47,ZTv+620,3310))
    q+=[box(x+e*(R_-470)-38,x+e*(R_-470)+38,y0-70,y0+10,ZTv+140,3480) for e in(-1,1)]+[box(x+e*(R_-470)-60,x+e*(R_-470)+60,y0-95,y0+10,ZTv,ZTv+150) for e in(-1,1)]
    return comp(q),comp(g),comp([gordijn(x-R_+90,x-R_+400,ZTv+660,2370,y0+140),gordijn(x-R_+540,x-20,ZTv+660,2370,y0+140),gordijn(x+20,x+R_-540,ZTv+660,2370,y0+140),gordijn(x+R_-400,x+R_-90,ZTv+660,2370,y0+140)])
P4,G4_,C4=pui4(0); mv=[M_(e*x,0,0) for e in(-1,1) for x in AXv]; reeksv('Terraspui',P4,mv,G2+'/Vensters','houtdonker'); reeksv('Terraspui - glas',G4_,mv,G2+'/Vensters','glas'); reeksv('Terraspui - gordijnen',C4,mv,G2+'/Vensters','gordijn')
hr=lambda r0,r1:rond(0,ZBv,r1).difference(rond(0,ZBv,r0)).intersection(sbox(-2e3,ZBv,2e3,1e4)); lun=[hr(1080,Rv),hr(600,650),hr(690,770),sbox(-Rv,ZBv,Rv,ZBv+75)]; sp_=[ln([(740*math.cos(a),ZBv+740*math.sin(a)),(1090*math.cos(a),ZBv+1090*math.sin(a))]).buffer(24,cap_style=2) for a in(.0,math.pi/4,math.pi/2,3*math.pi/4,math.pi)]
reeksv('Lunetvenster',comp([pp(p,S+130,S+210) for p in lun]+[pp(p,S+140,S+200) for p in sp_]+[pp(sbox(e*300-28,ZBv,e*300+28,ZBv+530),S+150,S+190) for e in(-1,1)]+[pp(hr(640,700),S+150,S+190)]),mv,G2+'/Vensters','houtdonker'); reeksv('Lunetvenster - glas',pp(rond(0,ZBv,1100).intersection(sbox(-2e3,ZBv+20,2e3,1e4)),S+168,S+171),mv,G2+'/Vensters','glas')
reeksv('Lunetvenster - vitrage',comp([gordijn(-590,590,ZBv+90,ZBv+300,S+250),gordijn(-420,420,ZBv+90,ZBv+470,S+262),gordijn(-1040,-780,ZBv+90,ZBv+330,S+250),gordijn(780,1040,ZBv+90,ZBv+330,S+250)]),mv,G2+'/Vensters','gordijn'); zetv('Vleugels - zaal erachter',paar(box(Wv+100,XWv-300,S+1500,S+1506,ZTv,5900)),G2+'/Vensters','nacht'); zetv('Vleugels - vloer en plafond',paar(comp([box(Wv,XWv-300,S+100,S+1500,ZTv-60,ZTv),box(Wv,XWv-300,S+350,S+1500,5900,5950)])),G2+'/Vensters','houtdonker')
# luifel met geschulpte rand
y0,z0_,z1_=0,3440,3700; LR_=(18040,17420)            # [F,B] links loopt de luifel door tot de gesloten kopmuur, rechts tot de bakstenen aanbouw
sk=App.Matrix(1,0,0,0, 0,1,0,0, 0,(z1_-z0_)/S,1,0, 0,0,0,1)
for LE,nm,fz in((LR_[0],'links',spiegel),(LR_[1],'rechts',lambda q:q)):
    n=int((LE-W-40)/76); golf=[(W+40+i*19,z0_+14*math.cos(i*math.pi/2)) for i in range(n*4+1)]
    P=Polygon(golf+[(x,z+7) for x,z in golf[::-1]]); f=pp(P,0,S+20); zet('Luifel %s - golfplaat'%nm,fz(f.transformGeometry(sk)),G2+'/Luifel','zink')
    schp=uu([sbox(W+40,3290,LE,3345)]+[Polygon([(x-185,3295),(x-150,3283),(x-95,3272),(x-58,3250)]+[(x+50*math.cos(a),3228+36*math.sin(a)) for a in np.linspace(math.pi,2*math.pi,9)]+[(x+58,3250),(x+95,3272),(x+150,3283),(x+185,3295)]) for x in np.arange(W+225,LE-150,370)]); zet('Luifel %s - geschulpte rand'%nm,fz(comp([pp(schp,-22,0),box(W+40,LE,-38,10,3340,3425),box(W+40,LE,-55,12,3405,3440)])),G2+'/Luifel','stuc2')      # [F] ronde lobben om de 0,37 m
    zet('Luifel %s - spanten'%nm,fz(comp([staaf((x,20,3385),(x,S,3650),60,90) for x in(W+90,AX[0],10310,AX[1],14110,AX[2],LE-60)]+[box(W+40,LE,0,70,3300,3380)])),G2+'/Luifel','houtdonker')
lk=comp([draai([(78,0),(78,60),(60,90),(74,180),(60,300),(42,340),(50,370),(36,400),(32,1500),(42,1520),(32,1540),(30,2050),(52,2090),(56,2130),(56,2190)])]+[buis((e*30,0,1750+90*i),(e*(60+70*i),0,1900+100*i),9) for e in(-1,1) for i in range(3)]); reeks('Luifelkolom',lk,[M_(e*x,125,ZT+310) for e in(-1,1) for x in(10310,14110)],G2+'/Luifel','ijzer'); reeks('Luifelkolom - voet',comp([box(-95,95,-95,95,0,285),box(-85,85,-85,85,285,312)]),[M_(e*x,125,ZT) for e in(-1,1) for x in(10310,14110)],G2+'/Luifel','hardsteen')
# zij- en achtermuren vleugels: baksteen [F zijkant, A indeling]
def bakmuur(nm,A,B,h,ops,groep,dik=300,sil=None,z0=0):
    """muur van A naar B (links->rechts van buiten, mm) met openingen (u,z,w,h,boog)"""
    M,L,n=vlak((A[0]/1000,A[1]/1000),(B[0]/1000,B[1]/1000)); P=(Polygon(sil) if sil else sbox(0,z0,L,h)); g=[rb(u,w/2,z,z+hh-w/2) if bo else sbox(u-w/2,z,u+w/2,z+hh) for u,z,w,hh,bo in ops]; Q=P.difference(uu(g)) if g else P
    zet(nm,_tr(pp(Q,0,dik),M),groep,'bakvoeg'); st=uu([x.buffer(210,join_style=1).difference(x.buffer(4)).intersection(sbox(-9e4,x.bounds[1]+(hh-w/2 if bo else hh)-(0 if bo else 0),9e4,9e4)) for x,(u,z,w,hh,bo) in zip(g,ops)]) if g else Polygon()
    bekleed(assen(M),Q.difference(st),RB('bak'),groep)
    if g:
        zet(nm+' - strekken',_tr(pp(st,-10,2),M),groep,'strek'); k=[];gl=[];do=[];na=[]
        for x,(u,z,w,hh,bo) in zip(g,ops):
            k.append(pp(x.difference(x.buffer(-75,join_style=2)),90,170)); i=x.buffer(-70,join_style=2); zi=z+hh-w/2 if bo else z+hh*.7; k.append(pp(i.intersection(uu([sbox(u-20,z,u+20,z+hh)]+[sbox(u-w,zi-20,u+w,zi+20)]+[sbox(u-w,z+(zi-z)*j/3-12,u+w,z+(zi-z)*j/3+12) for j in(1,2)])),100,155)); gl.append(pp(i,126,129)); do.append(box(u-w/2-60,u+w/2+60,-60,90,z-90,z)); na.append(pp(x,dik-6,dik-1))
        for a,b,c_ in((' - kozijnen',k,'houtdonker'),(' - glas',gl,'glas'),(' - dorpels',do,'hardsteen'),(' - kamer',na,'nacht')): zet(nm+a,_tr(comp(b),M),groep,c_)
    return M,L
Y1=S+WD
KZ=lambda z:z*VK                                   # hoogten gelijk met de voorgevel van de vleugel
for e,nm in((1,'rechts'),(-1,'links')):            # [B] sloopfoto 1963: gepleisterd, zonder vensters; penanten op de hoeken, blokken onder de cordonlijst, omlijst vlak erboven
    X_=lambda x0,x1,y0,y1,z0,z1:box(min(e*(XW+x0),e*(XW+x1)),max(e*(XW+x0),e*(XW+x1)),y0,y1,z0,z1); pa=((S,S+460),(Y1-460,Y1)); gz='/Zij- en achtergevels'
    ko=[(3500,1080,170,170),(4150,420,150,190),(9010,400,140,110),(9350,400,140,110)]; kg=[X_(-120,99,y,y+b_,z,z+h_) for y,z,b_,h_ in ko]
    zet('Zijgevel '+nm,X_(-350,0,S+350,Y1,0,6500).cut(kg),G2+gz,'stuc'); zet('Zijgevel %s - bovenrand'%nm,X_(-350,-2,S+350,Y1,6500,KZ(6790)),G2+gz,'stuc'); zet('Zijgevel %s - keldergaten'%nm,comp([X_(-119,-112,y,y+b_,z,z+h_) for y,z,b_,h_ in ko]),G2+gz,'nacht')
    zet('Zijgevel %s - plint'%nm,comp([X_(0,45,S,Y1,0,KZ(ZTv+170))]).cut(kg),G2+gz,'stuc2'); q=[]
    for i in range(7):
        z=ZTv+190+zb_*i; z0,z1=KZ(z+7),KZ(z+zb_-7); q+=[X_(0,20,pa[0][1]+8,pa[1][0]-8,z0,z1).cut(kg)]+[X_(0,42,*p_,z0,z1) for p_ in pa]
    zet('Zijgevel %s - blokken'%nm,comp(q),G2+gz,'stuc')
    y0_,y1_,z0_2,z1_2=S+640,Y1-640,4330,5620; zet('Zijgevel %s - penanten en omlijst vlak'%nm,comp([X_(0,30,*p_,KZ(ZBv),KZ(5760)) for p_ in pa]+[X_(0,12,*p_,KZ(5760),KZ(6345)) for p_ in pa]+[X_(0,24,y0_,y1_,z0_2,z1_2).cut(X_(-9,99,y0_+70,y1_-70,z0_2+70,z1_2-70))]),G2+gz,'stuc2')
    A_,B_=((XW,Y1),(HB,Y1)) if e>0 else ((-HB,Y1),(-XW,Y1)); ops=[(XW-pm(18.85),ZT+450,1150,2700,1)] if e>0 else []; bakmuur('Achtergevel vleugel '+nm,A_,B_,6500,ops,G2+'/Zij- en achtergevels')
# [B] kopmuur aan het eind van het linker bordes, met regenpijp op de hoek
zet('Kopmuur bordes links',comp([box(-XW-6,-XW+300,-118,S-2,0,3620),box(-XW-45,-XW+330,-140,S,3620,3700)]),G2+'/Zij- en achtergevels','stuc'); zet('Kopmuur - plint',box(-XW-40,-XW+306,-162,S,0,KZ(ZTv+170)).cut(box(-XW,-XW+400,-118,S+9,-9,2e3)),G2+'/Zij- en achtergevels','stuc2')
# [F] bakstenen aanbouw op het rechter bordes: voorkant, raamstrook en hoogte van de foto; breedte en diepte [A]
AB=(17420,20900,-820,5200,4010); GA=G2+'/Aanbouw rechts'; RW=(17740,20560,1010,3390)
for nm_,A_,B_ in(('links',(AB[0],S),(AB[0],AB[2])),('rechts',(AB[1],AB[2]),(AB[1],AB[3])),('achter',(AB[1],AB[3]),(XW,AB[3]))): bakmuur('Aanbouw - '+nm_,A_,B_,AB[4]-240,[],GA,dik=220)
M_a,_=bakmuur('Aanbouw - voor',(AB[0],AB[2]),(AB[1],AB[2]),AB[4]-240,[],GA,dik=220,sil=[(0,0),(3480,0),(3480,AB[4]-240),(3190,AB[4]-240),(3190,RW[2]),(RW[0]-AB[0],RW[2]),(RW[0]-AB[0],AB[4]-240),(0,AB[4]-240)])
zet('Aanbouw - latei',box(RW[0]-60,20610,AB[2]-12,AB[2]+220,RW[3],AB[4]-240),GA,'hardsteen'); zet('Aanbouw - dorpel',box(RW[0]-70,RW[1]+70,AB[2]-70,AB[2]+100,RW[2]-90,RW[2]),GA,'hardsteen')
zet('Aanbouw - boeideel',comp([box(AB[0]-90,AB[1]+90,AB[2]-90,AB[3]+90,AB[4]-240,AB[4]-60).cut(box(XW-600,XW,S-150,AB[3]+200,3e3,5e3)),box(AB[0]-120,AB[1]+120,AB[2]-120,AB[3]+120,AB[4]-60,AB[4]).cut(box(XW-600,XW,S-150,AB[3]+200,3e3,5e3))]),GA,'houtdonker')
nv=3; bv=(RW[1]-RW[0])/nv; q=[]; g=[]; c_=[]
for i in range(nv):
    a_=RW[0]+i*bv; m_=a_+bv/2; q.append(box(a_,a_+bv,AB[2]+70,AB[2]+150,RW[2],RW[3]).cut([box(x0,x1,AB[2],AB[2]+300,z0,z1) for x0,x1 in((a_+70,m_-28),(m_+28,a_+bv-70)) for z0,z1 in((RW[2]+90,2220),(2300,2880),(2905,RW[3]-70))])); q.append(box(a_+40,a_+bv-40,AB[2]+45,AB[2]+75,2215,2300))
    g.append(box(a_+40,a_+bv-40,AB[2]+108,AB[2]+111,RW[2]+40,RW[3]-40)); c_+=[gordijn(a_+80,m_-30,RW[2]+100,2210,AB[2]+230),gordijn(m_+30,a_+bv-80,RW[2]+100,2210,AB[2]+230)]
zet('Aanbouw - ramen',comp(q),GA,'houtdonker'); zet('Aanbouw - glas',comp(g),GA,'glas'); zet('Aanbouw - gordijnen',comp(c_),GA,'gordijn'); zet('Aanbouw - kamer',box(RW[0]-100,RW[1]+100,AB[2]+420,AB[2]+426,RW[2]-50,RW[3]+50),GA,'nacht')
log('vleugels')
# ================================================================ 3. grote zaal [K omvang, A indeling]
ZE=dakz(HB)-120; yz=[pm(y) for y in(15.5,19.9,24.3,28.9)]; kol_=[pm(y) for y in(13.35,17.7,22.1,26.5)]      # [T] traveeen van de zaal: hart vakken en kolommen
for e,nm in((1,'rechts'),(-1,'links')):            # [B 1901] hoge bakstenen zijmuur met smalle ramen in paren vlak onder de goot; onder de toiletten en een deur [T]
    A_,B_=((HB,YZ),(HB,HD)) if e>0 else ((-HB,HD),(-HB,YZ)); u_=lambda y:(y-YZ) if e>0 else HD-y
    ops=[(u_(y+f*520),4050,620,1850,1) for y in yz for f in(-1,1)]+[(u_(yz[1]+pm(1.6)),300,pm(1.35),2550,1),(u_(yz[2]),1300,1000,1500,1)]; M,_=bakmuur('Zaal - zijgevel '+nm,A_,B_,ZE,ops,G3,sil=None)
    li=[]; mu=kol_[1:]+[HD-250]
    for y in mu: x=min(e*HB,e*(HB+110)),max(e*HB,e*(HB+110)); li.append(box(*x,y-230,y+230,0,ZE-420)); bekleed((V(e*(HB+110),y-e*230,0),V(0,e,0),V(0,0,1),V(e,0,0)),sbox(0,0,460,ZE-430),RB('bak'),G3); [bekleed((V(e*HB,y+f*230,0),V(e,0,0),V(0,0,1),V(0,f,0)),sbox(0,0,110,ZE-430),RB('bak'),G3) if e*f<0 else bekleed((V(e*(HB+110),y+f*230,0),V(-e,0,0),V(0,0,1),V(0,f,0)),sbox(0,0,110,ZE-430),RB('bak'),G3) for f in(-1,1)]
    zet('Zaal - lisenen '+nm,comp(li),G3,'bakvoeg')
zq=sbox(-HB,TB,HB,HD); zk_=uu([sbox(HB-50,YZ+100,HB+900,HD+900),sbox(-HB-900,YZ+100,-HB+50,HD+900)]).difference(sbox(-HB-40,HD,HB+40,HD+950)); zet('Zaal - gootlijst',lijst(zq,[(ZE-420,ZE-360,150),(ZE-360,ZE-180,140),(ZE-180,ZE-140,200),(ZE-140,ZE-40,300),(ZE-40,ZE+30,360)],zk_),G3,'stuc2'); reeks('Zaal - tandlijst',box(-45,45,-90,0,-110,0),[rot(e*(HB+140),y,ZE-190,e*90) for e in(-1,1) for y in np.arange(YZ+260,HD-100,190)],G3,'stuc2')
sil=[(0,0),(2*HB,0),(2*HB,ZE),(HB,dakz(0)+0),(0,ZE)]; bakmuur('Zaal - achtergevel',(HB,HD),(-HB,HD),0,[(HB+e*pm(8.45),150,pm(1.5),2500,1) for e in(-1,1)]+[(HB+e*pm(6.0),4750,900,1700,1) for e in(-1,1)],G3,sil=sil)      # [T] deuren aan het eind van de gangen; ramen boven [A]
# ---------------------------------------------------------------- toneel, kleedkamers, achteringang [T plattegrond, A hoogten]
GT=G3+'/Toneel en kleedkamers'; HN=3650; HT=ZE        # hoogte van de lage ring; goot van het toneel
def bocht(cx,cy,R,a0,a1,n): return [(cx+R*math.sin(a),cy+R*math.cos(a)) for a in np.linspace(a0,a1,n+1)]
def ringmuur(nm,pts,z0,z1,groep,dik=300,over={}):
    """muur langs een veelhoekslijn (buitenkant links van de looprichting, van buiten gezien links naar rechts); over = {vak: openingen}"""
    vol=[]
    for i,(p,q) in enumerate(zip(pts,pts[1:])):
        if i in over: bakmuur(nm+' - vak %d'%i,p,q,z1,over[i],groep,dik=dik,z0=z0); continue
        M,L,n=vlak((p[0]/1000,p[1]/1000),(q[0]/1000,q[1]/1000)); vol.append((p,q,n)); bekleed(assen(M),sbox(0,z0,L,z1),RB('bak'),groep)
    if vol:
        w=uu([Polygon([p,q,(q[0]-n[0]*dik,q[1]-n[1]*dik),(p[0]-n[0]*dik,p[1]-n[1]*dik)]).buffer(1,join_style=2) for p,q,n in vol]).buffer(-1,join_style=2); zet(nm,plan(w,z0,z1),groep,'bakvoeg')
xt,yt=pm(4.39),pm(33.39); TON=[(xt,HD)]+bocht(0,yt,xt,math.pi/2,-math.pi/2,24)+[(-xt,HD)]
ringmuur('Toneel - ronde muur',TON,HN-60,HT,GT)
xk,yk,xp,yp_=pm(7.41),pm(33.97),pm(4.33),pm(37.57); cb,Rb,xb=pm(33.25),pm(5.79),pm(4.09); ah=math.asin(xb/Rb); ad=math.asin(pm(1.05)/Rb)
BO=bocht(0,cb,Rb,ah,ad,7)+bocht(0,cb,Rb,-ad,-ah,7); RND=[(xk,HD),(xk,yk),(xp,yp_)]+BO+[(-xp,yp_),(-xk,yk),(-xk,HD)]
ls=math.hypot(xp-xk,yp_-yk); wu=(pm(1.47),pm(3.47)); kr=[(u,1150,pm(1.32),1750,1) for u in wu]; ks=[(ls-u,1150,pm(1.32),1750,1) for u in wu]
nd=3+7; ringmuur('Kleedkamers en achteringang',RND,0,HN,GT,over={1:kr,nd:[(pm(1.05),150,pm(1.55),2650,1)],len(RND)-3:ks})
def deurblad(nm,M,u,w,z,h,groep,y=80):
    q=[box(u-w/2+70,u+w/2-70,y,y+60,z,z+h)]+[box(u+f*w/4-w*.15,u+f*w/4+w*.15,y-14,y,z+a*h,z+b*h) for f in(-1,1) for a,b in((.08,.42),(.5,.92))]+[box(u-9,u+9,y-10,y,z,z+h)]; zet(nm,_tr(comp(q),M),groep,'houtdonker')
Md,_,_=vlak(tuple(v/1000 for v in RND[nd]),tuple(v/1000 for v in RND[nd+1])); deurblad('Achteringang - deuren',Md,pm(1.05),pm(1.55),150,1850,GT)
Me,_,_=vlak((HB/1000,HD/1000),(-HB/1000,HD/1000)); [deurblad('Gang %s - einddeur'%nm,Me,HB+e*pm(8.45),pm(1.5),150,1750,G3) for e,nm in((-1,'rechts'),(1,'links'))]
for e,nm in((1,'rechts'),(-1,'links')):
    A_,B_=((HB,YZ),(HB,HD)) if e>0 else ((-HB,HD),(-HB,YZ)); Mz,_,_=vlak(tuple(v/1000 for v in A_),tuple(v/1000 for v in B_)); y=yz[1]+pm(1.6); deurblad('Gang %s - tuindeur'%nm,Mz,(y-YZ) if e>0 else HD-y,pm(1.35),300,1800,G3)
RP=Polygon(RND); TP_=Polygon(TON); vrijk=sbox(-9e4,HD+2,9e4,9e4)
zet('Kleedkamers - kroonlijst',lijst(RP,[(HN-330,HN-280,40),(HN-280,HN-90,30),(HN-90,HN-40,110),(HN-40,HN+60,170),(HN+60,HN+90,150)],vrijk),GT,'stuc2'); zet('Kleedkamers - plat dak',plan(RP.buffer(-20).difference(TP_.buffer(-60)),HN-60,HN+35),G4,'zink'); zet('Kleedkamers - loodaansluiting',plan(TP_.buffer(14,join_style=2).difference(TP_.buffer(-10)).intersection(vrijk),HN+30,HN+210),G4,'zink')
zet('Toneel - gootlijst',lijst(TP_,[(HT-420,HT-360,60),(HT-360,HT-180,45),(HT-180,HT-140,100),(HT-140,HT-40,170),(HT-40,HT+30,230)],vrijk),GT,'stuc2')
zet('Achteringang - stoep',plan(Polygon([(-pm(1.1),pm(38.9)),(pm(1.1),pm(38.9)),(pm(1.1),pm(39.7)),(-pm(1.1),pm(39.7))]),0,140),GT,'hardsteen')
# ---------------------------------------------------------------- toiletten, wasplaats, kelderingang [T, hoogten A]
GU=G3+'/Lage uitbouwen'
def uitbouw(nm,x0,x1,y0,y1,zh,zl,kant,ops):
    """lage uitbouw met lessenaarsdak; kant 'x+'/'x-' = aflopend naar +x/-x, 'y' = aflopend naar achteren (m)"""
    x0,x1,y0,y1=[pm(v) for v in(x0,x1,y0,y1)]; f={'x+':lambda x,y:zh+(zl-zh)*(x-x0)/(x1-x0),'x-':lambda x,y:zh+(zl-zh)*(x1-x)/(x1-x0),'y':lambda x,y:zh+(zl-zh)*(y-y0)/(y1-y0)}[kant]
    for zd,A,B in(('zijkant r',(x1,y0),(x1,y1)),('achter',(x1,y1),(x0,y1)),('zijkant l',(x0,y1),(x0,y0)),('voor',(x0,y0),(x1,y0))):
        if zd=='voor' or (kant=='x+' and zd=='zijkant l') or (kant=='x-' and zd=='zijkant r'): continue
        L=math.hypot(B[0]-A[0],B[1]-A[1]); bakmuur('%s - %s'%(nm,zd),A,B,0,ops.get(zd,[]),GU,dik=220,sil=[(0,0),(L,0),(L,f(*B)-20),(0,f(*A)-20)])
    o=150; kx0,kx1=x0-(o if kant!='x+' else 0),x1+(o if kant!='x-' else 0); k_=[(kx0,y0-(o if kant!='y' else 0)*0),(kx1,y0),(kx1,y1+o),(kx0,y1+o)]; b_=[(x,y,f(x,y)-20) for x,y in k_]; d_=[(x,y,z+75) for x,y,z in b_]
    zet(nm+' - dak',veelvlak([b_,d_]+[[b_[i],b_[(i+1)%4],d_[(i+1)%4],d_[i]] for i in range(4)]),G4,'zink')
wr=lambda *us:[(pm(u),1650,420,700,0) for u in us]
uitbouw('Toiletten rechts',9.72,11.06,11.5,18.16,3500,2850,'x+',{'zijkant r':wr(2.9,3.95,5.1,6.15)}); uitbouw('Toiletten links',-11.2,-9.72,11.5,18.16,3500,2850,'x-',{'zijkant l':wr(.55,1.65)+[(pm(4.3),1250,900,1100,0)]})
uitbouw('Wasplaats',11.06,17.4,11.5,13.75,3400,2750,'y',{'achter':wr(1.9,3.7,5.9),'zijkant r':[(pm(1.1),150,860,2050,0)]}); uitbouw('Kelderingang',-15.65,-11.2,11.5,13.8,3400,2750,'y',{'achter':[(pm(2.2),1300,1000,1000,0)]})
# ---------------------------------------------------------------- tuinmuren achter de vleugels [T, hoogte A]
GM='5 Bordes en terras/Tuinmuren'; ZM_=2500
for e,nm in((1,'rechts'),(-1,'links')):
    P3=[(e*pm(20.8),pm(11.5)),(e*pm(24.45),pm(14.05)),(e*pm(9.95),pm(31.0))]; P3=P3 if e>0 else P3[::-1]
    for i,(p,q) in enumerate(zip(P3,P3[1:])):
        kort=(i==0)==(e>0); L=math.hypot(q[0]-p[0],q[1]-p[1]); up=L/2 if kort else (pm(9.6) if e>0 else L-pm(9.6)); wp=pm(1.15); nn='Tuinmuur %s %s'%(nm,'kort' if kort else 'lang')
        M,_,n=vlak((p[0]/1000,p[1]/1000),(q[0]/1000,q[1]/1000)); Q=sbox(0,0,L,ZM_).difference(rb(up,wp/2,60,1750)); zet(nn,_tr(pp(Q,0,250),M),GM,'bakvoeg'); bekleed(assen(M),Q,RB('bak'),GM); bekleed((V(q[0]-n[0]*250,q[1]-n[1]*250,0),V(p[0]-q[0],p[1]-q[1],0).normalize(),V(0,0,1),V(-n[0],-n[1],0)),shapely.affinity.scale(Q,-1,1,origin=(L/2,0)),RB('bak'),GM)
        zet(nn+' - dekplaat',_tr(comp([box(-20,L+20,-50,300,ZM_,ZM_+70)]),M),GM,'hardsteen'); deurblad(nn+' - poort',M,up,wp,60,1700+wp*.25,GM,y=90)
        if not kort:
            pe=[L*k/9 for k in range(1,9) if abs(L*k/9-up)>900]; zet(nn+' - penanten',_tr(comp([box(u-190,u+190,-95,0,0,ZM_-120) for u in pe]+[box(u-215,u+215,-120,0,ZM_-120,ZM_-60) for u in pe]),M),GM,'bakvoeg')
            for u in pe:
                o_=lambda x,y:M.multiply(V(x,y,0)); X_x=V(M.A11,M.A21,0); N_=V(n[0],n[1],0); bekleed((o_(u-190,-95),X_x,V(0,0,1),N_),sbox(0,0,380,ZM_-125),RB('bak'),GM); bekleed((o_(u-190,0),N_,V(0,0,1),X_x*-1),sbox(0,0,95,ZM_-125),RB('bak'),GM); bekleed((o_(u+190,-95),N_*-1,V(0,0,1),X_x),sbox(0,0,95,ZM_-125),RB('bak'),GM)
# [F] achter de torens loopt de zijmuur van de zaal gelijk met de toren door, met een lage kroonlijst; pas achter de vleugels wordt de zaal breder [K]
zet('Zaal - zijmuur boven de vleugels',paar(box(W-300,W,TB-20,YZ+120,5e3,8420)),G3,'stuc'); zet('Zaal - lijst boven de vleugels',paar(comp([box(W-60,W+e,TB,YZ-200,a,b) for a,b,e in((8330,8380,40),(8380,8415,140),(8415,8535,260),(8535,8575,300))])),G3,'stuc2')
zet('Zaal - topmuur achter de vleugels',paar(pp(Polygon([(W-100,5e3),(HB+430,5e3),(HB+430,dakz(HB+430)-15),(W-100,dakz(W-100)-15)]),YZ-40,YZ+15)),G3,'stuc')
log('zaal')
# ================================================================ 4. daken
m=lambda v:v/1000; hb=m(HB)+.42; hv=6.50; h0=[(p_,[(0,0,m(NOKZ),HEL,0),(0,0,m(NOKZ),-HEL,0)]) for p_ in([(-hv,m(TB)),(hv,m(TB)),(hv,m(YZ)+.05),(-hv,m(YZ)+.05)],[(-hb,m(YZ)),(hb,m(YZ)),(hb,m(HD)-.04),(-hb,m(HD)-.04)])]
x0,x1,ya,yb=5.2,m(XW)+.5,m(S)-.5,m(Y1)+.35; ym=(ya+yb)/2; ZV=8.5; XN=15.17; tz=(ZV-6.85)/(ym-ya); tx=(ZV-6.85)/(x1-XN);   # [F] nok en begin van het schild van de foto, met de nieuwe diepte
SGB=[(1.66,-.36),(1.53,-.23),(1.41,-.045)]      # uitsparing binnen de boog van het segmentfronton (halve breedte, diepte t.o.v. S), trapsgewijs met de profielen mee: het dak begint daar pas achter het gladde veld, anders liggen de leien ervoor
_xa=m(AX[1]); _in=[(ya,)]+[(m(S)+d,) for _,d in SGB]; uits=[p for i_,(b,_) in enumerate(SGB) for p in((_xa-b,_in[i_][0]),(_xa-b,_in[i_+1][0]))]+[p for i_,(b,_) in reversed(list(enumerate(SGB))) for p in((_xa+b,_in[i_+1][0]),(_xa+b,_in[i_][0]))]
vl=lambda e:(([(e*x0,ya)]+[(e*x,y) for x,y in uits]+[(e*x1,ya),(e*x1,yb),(e*x0,yb)])[::e],[(0,ya,6.85,0,tz),(0,yb,6.85,0,-tz),(e*x1,0,6.85,-e*tx,0)])
dakunie('Dakschilden',h0+[vl(1),vl(-1)],6.81,'ruit',G4)
zet('Segmentfronton - zinken strook',paar(comp([box(AX[1]-1000*b,AX[1]+1000*b,1000*_in[i_][0],1000*_in[i_+1][0],6810,6846) for i_,(b,_) in enumerate(SGB)])),G4,'zink')
rt=m(xt)+.24; zt_=m(HT)+.03+HEL*rt; nr=14; tdak=[(rt,m(HD)-.05)]+[(rt*math.cos(a),m(yt)+rt*math.sin(a)) for a in np.linspace(0,math.pi,nr+1)]+[(-rt,m(HD)-.05)]; co_=math.cos(math.pi/nr/2)
dakunie('Toneel - dak',[(tdak,[(0,m(yt),zt_,-HEL,0),(0,m(yt),zt_,HEL,0)]+[(0,m(yt),zt_,-HEL/co_*math.cos(a),-HEL/co_*math.sin(a)) for a in (np.arange(nr)+.5)*math.pi/nr])],m(HT)-.02,'ruit',G4); zet('Toneel - nok en makelaar',comp([buis((0,HD,1000*zt_+10),(0,yt,1000*zt_+10),55),draai([(95,0),(60,60),(40,240),(85,330),(0,430)]).translated(V(0,yt,1000*zt_-20))]),G4,'zink')
zet('Dakschild voor',paar(pp(Polygon([(0,NOKZ),(3560,dakz(3560)),(3560,dakz(3560)-140),(0,NOKZ-140)]),YP-200,TB+40)),G4,'pan')
for e in(-1,1):                                    # leien op het voorste dakdeel, boven de loggia
    n=V(e*HEL,0,1); n.normalize(); u=V(0,0,1).cross(n); u.normalize(); L=TB+40-(YP-200); bekleed((V(e*3560,YP-200 if u.y>0 else TB+40,dakz(3560)),u,n.cross(u),n),sbox(0,0,L,3560*math.hypot(1,HEL)),DAKRIJ['ruit'],G4)
NK=[((0,-.05,m(NOKZ)),(0,m(HD)+.12,m(NOKZ)))]+[p for e in(-1,1) for p in(((e*6.2,ym,ZV),(e*XN,ym,ZV)),((e*x1,ya,6.85),(e*XN,ym,ZV)),((e*x1,yb,6.85),(e*XN,ym,ZV)))]
zet('Vorsten - zink',comp([buis([1000*v for v in a],[1000*v for v in b],62) for a,b in NK]),G4,'zink'); zet('Achtergevel zaal - windveren',(lambda s:paar(s))((lambda s:(s.rotate(V(0,0,0),V(0,1,0),hoek),s.translate(V(0,HD+60,NOKZ)),s.common(box(0,HB+420,HD-50,HD+400,4e3,14e3)))[2])(box(-300,LR*2.2,0,60,-330,20))),G4,'stuc2')
def schst(x,y,b,d,z0,z1):
    zet('Schoorsteen %.0f %.0f'%(x/100,y/100),comp([box(x-b,x+b,y-d,y+d,z0,z1),box(x-b-60,x+b+60,y-d-60,y+d+60,z1-420,z1-300),box(x-b-80,x+b+80,y-d-80,y+d+80,z1,z1+90)]),G4,'bakvoeg')
    for o,u,n,L in((V(x-b,y-d,0),V(1,0,0),V(0,-1,0),2*b),(V(x+b,y-d,0),V(0,1,0),V(1,0,0),2*d),(V(x+b,y+d,0),V(-1,0,0),V(0,1,0),2*b),(V(x-b,y+d,0),V(0,-1,0),V(-1,0,0),2*d)): bekleed((o,u,V(0,0,1),n),sbox(0,z0,L,z1-420),RB('bak'),G4); bekleed((o,u,V(0,0,1),n),sbox(0,z1-300,L,z1),RB('bak'),G4)
    reeks('Schoorsteenpot %.0f %.0f'%(x/100,y/100),draai([(120,0),(105,250),(125,260),(125,320)]),[M_(x+f*b*.5,y,z1+90) for f in(-1,1)],G4,'pot')
schst(14850,1000*ym,290,290,7600,9340)                # [F,B] op de nok van de rechtervleugel; de zaal had geen gemetselde schoorstenen
VKP=lambda h,r:comp([draai([(r,-260),(r,h-130),(r*1.25,h-105),(r*1.55,h-75),(r*1.55,h),(r*1.2,h+35)])])      # [B,T] vijf ronde kappen op de nok, vier boven de kolommen van de zaal; grotere laag op het dakvlak (+-1 m)
reeks('Ventilatiekap nok',VKP(620,155),[M_(0,1000*y,NOKZ+20) for y in[m(pm(v)) for v in(5.5,13.35,17.7,22.1,26.5)]],G4,'zink'); reeks('Ventilatiekap dakvlak',VKP(820,220),[M_(e*5400,y,dakz(5400)) for e in(-1,1) for y in(12200,14900)],G4,'zink')
reeks('Regenpijp',comp([buis((0,-70,60),(0,-70,6350),45)]+[Part.makeCylinder(54,60,V(0,-70,z)) for z in(300,2300,4300,6200)]),[rot(e*(XW+45),1000*ym,0,e*90) for e in(-1,1)],G4,'zink'); zet('Regenpijp kopmuur',comp([buis((-XW-95,-60,40),(-XW-95,-60,3600),42)]+[Part.makeCylinder(50,50,V(-XW-95,-60,z)) for z in(500,1900,3200)]),G4,'zink'); zet('Beschermpijp toren rechts',box(W-70,W+20,-75,-28,140,2450),G4,'zink')      # [F]
# ================================================================ 5. bordessen en terras
q=[box(W,XW-20,-100,S,0,ZT-60),box(W-10,XW-20,-150,S,ZT-60,ZT)]; trp=lambda x0,x1,n,y0,z1,d:[box(x0,x1,y0-d*(i+1),y0,0,z1-(z1/(n+1))*(i+1)) for i in range(n)]
zet('Bordes links',spiegel(comp(q)),G5,'stuc'); zet('Trap links',spiegel(comp(trp(10560,13580,5,-100,ZT,180))),G5,'hardsteen'); wg=lambda x:comp([veelvlak([[(x,-100,0),(x,-1060,0),(x,-1060,160),(x,-100,ZT)],[(x+320,-100,0),(x+320,-1060,0),(x+320,-1060,160),(x+320,-100,ZT)],[(x,-100,0),(x+320,-100,0),(x+320,-1060,0),(x,-1060,0)],[(x,-1060,0),(x+320,-1060,0),(x+320,-1060,160),(x,-1060,160)],[(x,-1060,160),(x+320,-1060,160),(x+320,-100,ZT),(x,-100,ZT)],[(x,-100,0),(x+320,-100,0),(x+320,-100,ZT),(x,-100,ZT)]]),box(x-30,x+350,-1180,-1000,0,215),staaf((x+160,-1040,190),(x+160,-90,ZT+30),70,380)]); zet('Trapwangen links',spiegel(comp([wg(10230),wg(13580)])),G5,'hardsteen')
zet('Bordes rechts',comp([box(W,17600,-100,S,0,ZT-60),box(W-10,17640,-150,S,ZT-60,ZT)]),G5,'hardsteen'); PH=400; zet('Trap rechts',comp([box(W+60-14*i,17560+40*i,-100-430*(i+1),-100,0,ZT-(ZT-PH)/3*(i+1)) for i in range(2)]),G5,'hardsteen')
# [F] terras loopt licht af naar het plein; links komt het bij de toren op straathoogte uit
TP=dict(A=(4320,-9220,240),B=(18130,-7940,240),C=(18630,-970,400),D=(6580,-1070,330),F=(6560,0,130),E=(3900,0,20)); PT=Polygon([TP[k][:2] for k in'ABCDFE'])
_v=lambda ks:veelvlak([[TP[k] for k in ks]]+[[(*TP[k][:2],-60) for k in ks]]+[[(*TP[a][:2],-60),(*TP[b][:2],-60),TP[b],TP[a]] for a,b in zip(ks,ks[1:]+ks[:1])])
zet('Terras - tegels',comp([_v('ABC'),_v('ACD'),_v('ADF'),_v('AFE')]),G5,'trottoir')
_a,_b=np.array(TP['A'][:2],float),np.array(TP['B'][:2],float); _u=(_b-_a)/np.hypot(*(_b-_a)); _n=np.array([_u[1],-_u[0]]); tr_=lambda d0,d1:Polygon([_a+_n*d0,_b+_n*d0,_b+_n*d1,_a+_n*d1])
zet('Terras - treden',comp([plan(tr_(-300,30),-60,246),plan(tr_(30,340),-60,164),plan(tr_(340,680),-60,82),plan(Polygon([_a-_u*380-_n*300,_a-_n*300,_a+_n*420,_a-_u*380+_n*420]),-60,262),plan(Polygon([_a-_u*560+_n*420,_a+_u*60+_n*420,_a+_u*60+_n*860,_a-_u*560+_n*860]),-60,120)]),G5,'hardsteen')
# [F] bestrating van het voorplein loopt door in het tuinpad
VP=Polygon([(-19000,1000),(-19000,-18300),(4830,-18200),(7630,-17390),(9920,-17580),(12800,-17780),(14320,-18460),(15970,-19340),(19450,-21320),(30000,-27800),(40000,-34500),(40000,-28300),(30000,-22200),(22000,-18200),(18840,-16710),(17760,-15910),(15770,-15350),(13740,-15100),(11050,-15160),(8800,-15020),(6030,-14160),(4940,-11580),(4320,-9220),(3900,0),(3900,1000)])
zet('Voorplein - tegels',plan(VP.difference(PT.buffer(5)).difference(sbox(-W,0,W,3e3)).difference(sbox(-XW-200,-100,-W,3e3)),-200,-4),G5,'trottoir')
# ================================================================ 6. straatmeubilair [F]
lan=comp([draai([(98,-150),(66,1130),(60,1165),(44,1185),(36,3150),(46,3160),(46,3215),(36,3230),(36,3480),(72,3540),(72,3570)]),buis((-155,0,3310),(155,0,3310),11),Part.makeSphere(18,V(-160,0,3310)),Part.makeSphere(18,V(160,0,3310))]); ML=[M_(7360,-17080,-100)*App.Placement(V(),App.Rotation(V(0,0,1),-30)).toMatrix(),M_(-16000,-27000,-100)]      # [F] plaats en maat
reeks('Lantaarn',lan,ML,G6,'ijzer'); reeks('Lantaarn - kap',draai([(122,4150),(122,4172),(112,4215),(75,4270),(28,4292),(0,4296)]),ML,G6,'zink'); reeks('Lantaarn - buizen',comp([buis((56*math.cos(a),56*math.sin(a),3570),(68*math.cos(a),68*math.sin(a),4170),19) for a in np.arange(6)*math.pi/3]),ML,G6,'lamp')
for x in(-3680,8250+1880): pass
zet('Bordje tapvergunning',comp([box(-3640,-3400,YP-44,YP-24,1560,1810),box(10020,10320,S-40,S-22,2130,2350)]),G6,'emaille')
# ================================================================ bekleding naar meshes
tot=0
for (g_,k_),l in BUF.items(): t=np.concatenate([a.reshape(-1,3,3) for a in l]); mesh('%s - bekleding %s'%(g_.split('/')[-1],k_),t,g_,k_)
print(tot,'driehoeken bekleding/mesh')
# ================================================================ op maat van de plattegrond [T]
import inspect
def rek_(s):
    """x en y x SCH, z x SCH*KZT; platte vormen blijven echte vlakken, ronde worden splinevlakken"""
    A=App.Matrix(SCH,0,0,0, 0,SCH,0,0, 0,0,SCH*KZT,0, 0,0,0,1); f=lambda p:V(p.x*SCH,p.y*SCH,p.z*SCH*KZT)
    if s.ShapeType=='Compound': return comp([rek_(q) for q in s.SubShapes])
    if s.ShapeType=='Solid' and len(s.Shells)==1 and all(q.Surface.TypeId=='Part::GeomPlane' for q in s.Faces) and all(q.Curve.TypeId=='Part::GeomLine' for q in s.Edges):
        try:
            fs=[]
            for q in s.Faces:
                ws=[Part.makePolygon([f(v.Point) for v in w.OrderedVertexes]+[f(w.OrderedVertexes[0].Point)]) for w in [q.OuterWire]+[w for w in q.Wires if not w.isSame(q.OuterWire)]]; fs.append(Part.Face(ws) if len(ws)>1 else Part.Face(ws[0]))
            r=Part.Solid(Part.Shell(fs))
            if r.Volume<0: r.reverse()
            if r.isValid() and abs(r.Volume/(s.Volume*SCH**3*KZT)-1)<1e-4: return r
        except Exception: pass
    return s.transformGeometry(A)
for k_,(s_,g_,kl_) in list(OB.items()):
    if s_ is not None: OB[k_]=(rek_(s_),g_,kl_)
    else: MES[k_]=MES[k_]*np.array([SCH,SCH,SCH*KZT],np.float32)
def matrek(q):
    q=App.Matrix(q); q.A14*=SCH; q.A24*=SCH; q.A34*=SCH*KZT; return q
for k_,(ms_,sc_) in list(IN.items()): IN[k_]=([matrek(q) for q in ms_],sc_)
log('op maat')
if not os.environ.get('ZONDER_KIOSK'): exec(open(ROOT+'/scripts/kiosk.py').read())
opslaan()
