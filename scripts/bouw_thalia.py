"""Sociëteit en concertzaal Thalia, Parade, Bergen op Zoom (C.P. van Genk, 1883; gesloopt in de jaren zestig) - FreeCAD-model van de buitenkant in de staat van 1962.
Assen: x langs de voorgevel (naar rechts gezien vanuit de tuin), y het gebouw in, z omhoog; x = 0 hart van de grote boog, y = 0 voorvlak van de torens, z = 0 straat. mm.
[F] = gemeten in de RCE-foto van 1962 (camera teruggerekend, schaal uit de kaart), [K] = topografische kaart 1915, [P] = prentbriefkaart 1900, [A] = aangenomen."""
import os; ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__))); NAAM='Thalia'
S_=os.path.dirname(os.path.abspath(__file__))
for f_ in('gereedschap.py','bekleding.py','beelden.py'): exec(open(S_+'/'+f_).read())
import shapely.affinity
ln=shapely.LineString; uu=shapely.union_all; tr2=shapely.affinity.translate
G1,G2,G3,G4,G5,G6='1 Middendeel','2 Vleugels','3 Grote zaal','4 Daken','5 Bordes en terras','6 Straatmeubilair'
TINT['bak']=['kerk0','kerk1','kerk2']; TINT['rood']=['kerk3','kerk4','kerk5']; STEEN['bak']=(208,208,9,8); STEEN['rood']=(208,208,8,7); TINT['ruit']=['lei0','lei1','lei2']; STEEN['ruit']=(330,330,9,9)
RB=lambda s:[(-1200+i*62.,-1200+(i+1)*62.,s) for i in range(480)]; DAKRIJ['ruit']=[(-70000+i*330.,-70000+(i+1)*330.,'ruit') for i in range(430)]
_bk=bekleed
def bekleed(as_,P,rijen,groep):                   # leien in ruitverband: zelfde bekleding, 45 graden gedraaid
    if rijen and rijen[0][2]=='ruit':
        o,u,v,n=as_; k=math.sqrt(.5); return _bk((o,u*k+v*k,v*k-u*k,n),shapely.affinity.rotate(P,-45,origin=(0,0)),rijen,groep)
    return _bk(as_,P,rijen,groep)
AS=lambda y,x=0:(V(x,y,0),V(1,0,0),V(0,0,1),V(0,-1,0))              # vlak naar de tuin op diepte y
# ---------------------------------------------------------------- hoofdmaten [F]
W,BR,O,YP,LO,YA=6560,3870,3160,300,3400,1860      # buitenkant torens, binnenkant torens, halve boog, terugsprong boogvlak, halve loggia, achterwand loggia
TB=2400; ZS,ZB,ZF,ZI,ZK=1100,4060,7020,7400,10450   # diepte torens; sokkel, balkonvloer, friesband, impost, kroonlijst
C=(W+BR)/2; HEL=.655; NOKZ=12560+110; dakz=lambda x:NOKZ-HEL*abs(x)
S,XW,ZT,ZW=1910,18000,970,6730; AX=(8250,12010,15740); R_=1140; WD=9500; HB,HD=8000,26000   # vleugelvlak, uiteinde, terras, goot, boogassen, straal; diepte vleugel, halve breedte en einde zaal [K]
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
    c,s=math.cos(a),math.sin(a); f=lambda u,v,y:(p[0]+u*c-v*s,-y-til,p[1]+u*s+v*c); m=[(0,0),(.22,.36),(.5,.5),(.78,.33),(1,0)]; t=[]; q=[f(L*u,w*v,h*.25) for u,v in m]; r=[f(L*u,-w*v,h*.25) for u,v in m]; n=[f(L*u,0,h*(.5+.9*math.sin(math.pi*u))) for u,_ in m]
    for i in range(4): t+=[(q[i+1],q[i],n[i]),(q[i+1],n[i],n[i+1]),(r[i],r[i+1],n[i]),(r[i+1],n[i+1],n[i])]
    lo=[(x,til*0+12,z) for x,_,z in q]; lr=[(x,12,z) for x,_,z in r]
    for i in range(4): t+=[(q[i],q[i+1],lo[i+1]),(q[i],lo[i+1],lo[i]),(r[i+1],r[i],lr[i]),(r[i+1],lr[i],lr[i+1])]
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
CV=lambda c:sbox(c-425,50,c+425,480).union(rond(c,-120,720).intersection(sbox(c-425,470,c+425,700)))     # kelderraam met segmentboog
F1=sbox(BR,0,W,ZK-350); gat=uu([sbox(C-540,ZB+20,C+540,6800),CV(C)])
romp=pp(F1.difference(gat),0,350).fuse([box(BR,W,350,TB,0,ZK-350)]) if False else comp([pp(F1.difference(gat),0,350),box(BR+20,W,350,TB,0,ZK-350)])
zet('Torens - romp',paar(romp),G1+'/Torens','stuc')
zet('Torens - aansluiting fronton',paar(comp([box(3560,BR+30,150,TB,9640,ZK),box(3300,BR+30,YP+440,TB,10000,10330)])),G1+'/Torens','stuc')
zet('Torens - sokkel',comp([paar(comp([pp(sbox(BR,0,W+70,ZS-90).difference(CV(C)),-70,0),box(W,W+70,0,S,0,ZS-90),profiel([(-70,ZS-90),(-70,ZS-60),(-28,ZS-10),(0,ZS-10),(0,ZS-90)],BR,W+20),box(W,W+30,0,S,ZS-90,ZS-30)]))]),G1+'/Torens','stuc2')
q=[]; z=ZS-10; blok=(ZB-160-(ZS-10))/7
for i in range(7):
    for P in[sbox(BR,z+7,W+26,z+blok-7).difference(uu([sbox(C-560,1380,C+560,2760),rond(C,2700,560)]))]: q.append(pp(P,-26,0))
    q.append(box(W,W+26,0,S,z+7,z+blok-7)); z+=blok
zet('Torens - rustica',paar(comp(q)),G1+'/Torens','stuc')
q=[]; z=ZB+20; bh=(ZF-z)/7                         # hoekblokken langs de balkonvensters
for i in range(7): q+=[pp(sbox(W-430,z+7,W+18,z+bh-7),-18,0),box(W,W+18,0,520,z+7,z+bh-7)]; z+=bh
zet('Torens - hoekblokken',paar(comp(q)),G1+'/Torens','stuc2')
zijv=[]                                            # zijkant: verdiept paneel en rond venster
zijv+=[comp([box(W,W+22,650,S-120,4450,6750).cut(box(W-5,W+40,760,S-230,4560,6640))]),box(W,W+40,300,S,ZI+130,ZI+170)]
zet('Torens - zijpanelen',paar(comp(zijv)),G1+'/Torens','stuc2')
keep=sbox(BR-60,-900,W+900,TB+900); keepS=keep.union(shapely.affinity.scale(keep,-1,1,origin=(0,0)))
zet('Torens - balkonlijst',lijst(TT,[(ZB-160,ZB-110,40),(ZB-110,ZB-30,90),(ZB-30,ZB+20,55)],keepS),G1+'/Lijsten','stuc2')
MID=sbox(-BR,YP,BR,TB); 
zet('Friesband en impostlijst',lijst(TT,[(ZF-40,ZF,30),(ZF,ZF+30,60),(ZF+30,ZF+300,18),(ZF+300,ZF+340,60),(ZF+340,ZF+390,110),(ZF+390,ZF+430,80)],keepS),G1+'/Lijsten','stuc2')
# medaillon, plaquette, paneel, vensteromlijsting
def ringen_(x,z,m): return comp([pp(rond(x,z,b).difference(rond(x,z,a)),y,0) for a,b,y in m])
md=lambda k:comp([pp(rond(C,8170,455),-8,0),ringen_(C,8170,[(455,500,-70),(500,560,-105),(560,640,-85),(640,690,-45)]),pp(Polygon([(C-190,7600),(C+190,7600),(C+230,7720),(C+150,7760),(C-150,7760),(C-230,7720)]),-120,0),pp(rb(C,95,8800,8900),-130,0),Part.makeSphere(75,V(C,-90,9040))])
zet('Medaillon - omlijsting',paar(md(1)),G1+'/Ornament','stuc2')
t=tak((C+230,7640),.55,900,1.05,8,230,90)+blad((C,8860),.35,330,130,45)+blad((C,8860),.95,260,110,45); t+=[tuple((2*C-x,y,z) for x,y,z in q[::-1]) for q in t]; mesh('Medaillon - lauwertakken',t+spm(t),G1+'/Ornament','stuc2')
def buste(e):
    d=[('k',(0,-30,40),(0,-20,250),165,105),('k',(-170,-20,190),(170,-20,190),95,95),('k',(0,-30,300),(5*e,-45,400),62,58),('e',(12*e,-70,520),(92,104,122)),('e',(-10*e,-20,560),(112,96,112)),('e',(52*e,-158,505),(20,30,26)),('e',(-60*e,-40,470),(56,58,80)),('e',(38*e,-105,420),(56,56,44)),('k',(-120,-90,230),(90,-120,100),40,46),('k',(60,-90,300),(-40,-130,120),34,40)]
    return vloei(d,[('k',(35*e,-172,548),(70*e,-165,548),10,8),('k',(-70,-160,120),(20,-140,280),12,10)],k=24,st=12)
for e,nm in((-1,'links'),(1,'rechts')): t=buste(-e)*np.array([.92,.8,.92],np.float32)+np.array([e*C,30,7830],np.float32); mesh('Medaillon - borstbeeld '+nm,t,G1+'/Ornament','beeldsteen')
pq=lambda:comp([pp(sbox(C-420,1560,C+420,2750).union(rond(C,2620,440).intersection(sbox(C-420,2700,C+420,3200))),-52,0),pp(rond(C,2600,640).difference(rond(C,2600,520)).intersection(sbox(C-560,2760,C+560,3400)),-130,0),box(C-560,C-400,-130,0,2690,2770),box(C+400,C+560,-130,0,2690,2770),pp(Polygon([(C-85,3000),(C+85,3000),(C+120,3270),(C-120,3270)]),-170,0),box(C-470,C+470,-80,0,1500,1565),Part.makeSphere(70,V(C,-50,1470))]+[box(C-300,C+300,-60,-50,z_,z_+16) for z_ in range(1800,2600,130)])
zet('Plaquettes',paar(pq()),G1+'/Ornament','stuc2')
pn=lambda x0,x1,z0,z1,y=0:comp([pp(sbox(x0,z0,x1,z1).difference(sbox(x0+45,z0+45,x1-45,z1-45)),y-30,y),pp(sbox(x0+75,z0+75,x1-75,z1-75),y-16,y)])
zet('Panelen onder de kroonlijst',comp([paar(pn(C-820,C+820,9180,9860))]+[paar(pn(a,b,5900,6330,S)) for a,b in((6950,9660),(10620,13400),(14360,17180))]),G1+'/Ornament','stuc2')
om=comp([pp(sbox(C-790,ZB+20,C+790,6980).difference(sbox(C-540,ZB,C+540,6800)),-45,0),pp(sbox(C-640,ZB+20,C+640,6880).difference(sbox(C-540,ZB,C+540,6800)),-75,0)]); zet('Balkonvensters - omlijsting',paar(om),G1+'/Vensters torens','stuc2')
M_=lambda x,y,z:schuif(x,y,z)
kl=[M_(e*C+f*715,-40,6990) for e in(-1,1) for f in(-1,1)]; reeks('Consoles balkonvensters',konsole(170,900,130),kl,G1+'/Ornament','stuc2')
reeks('Consoles onder balkon',konsole(300,1080,560),[M_(e*C+f*760,0,ZB-150) for e in(-1,1) for f in(-1,1)],G1+'/Balkons','stuc2')
reeks('Consoles onder kroonlijst',konsole(290,1080,330),[M_(e*C+f*1010,0,10010) for e in(-1,1) for f in(-1,1)],G1+'/Ornament','stuc2')
reeks('Rozet',comp([Part.makeSphere(46,V(0,0,0)).common(box(-60,60,-60,0,-60,60))]+[Part.makeSphere(24,V(46*math.cos(a),-8,46*math.sin(a))) for a in np.arange(6)*math.pi/3]),[M_(e*C+i*330,-18,7185) for e in(-1,1) for i in range(-2,3)]+[M_(x+i*290,YA-68,7185) for x in(-2590,0,2590) for i in(-1,0,1)],G1+'/Ornament','stuc2')
zet('Friesband - parelsnoer',comp([buis((e*C-660,-22,7185),(e*C+660,-22,7185),11) for e in(-1,1)]+[buis((x-300,YA-72,7185),(x+300,YA-72,7185),11) for x in(-2590,0,2590)]),G1+'/Ornament','stuc2')
# ramen torens: hoog venster met siersmeedwerk
q=[box(C-540,C+540,150,230,ZB+20,6800).cut([box(C-460,C-28,100,300,ZB+100,6000),box(C+28,C+460,100,300,ZB+100,6000),box(C-460,C+460,100,300,6090,6720)])]; zet('Torenvensters - kozijn',paar(comp(q)),G1+'/Vensters torens','houtdonker'); zet('Torenvensters - glas',paar(box(C-500,C+500,185,188,ZB+60,6760)),G1+'/Vensters torens','glas'); zet('Torenvensters - kamer',paar(box(C-540,C+540,342,349,ZB+20,6800)),G1+'/Vensters torens','nacht')
def krul(x,z,r,a0,a1,y=0,d=5,n=8): return [buis((x+r*math.cos(a0+(a1-a0)*i/n),y,z+r*math.sin(a0+(a1-a0)*i/n)),(x+r*math.cos(a0+(a1-a0)*(i+1)/n),y,z+r*math.sin(a0+(a1-a0)*(i+1)/n)),d) for i in range(n)]
ro=[box(C-520+i*80-4,C-520+i*80+4,92,100,ZB+20,6780) for i in range(14)]+[box(C-530,C+530,90,98,z_-4,z_+4) for z_ in np.arange(ZB+140,6750,150)]; zet('Torenvensters - rooster',paar(comp(ro)),G1+'/Vensters torens','ijzer')
reeks('Torenvensters - sierkrul',comp(sum([krul(e*120,f*150,115,(math.pi if e>0 else 0),(math.pi if e>0 else 0)+e*f*4.6,0,7) for e in(-1,1) for f in(-1,1)],[])+[Part.makeSphere(26,V(0,0,0))]),[M_(e*C,86,z_) for e in(-1,1) for z_ in(4700,5450,6200)],G1+'/Vensters torens','ijzer')
zet('Kelderramen - luiken',paar(comp([pp(CV(C).buffer(-12),90,130)]+[box(C-6+i*140,C+6+i*140,80,92,60,560) for i in(-2,-1,0,1,2)])),G1+'/Torens','stuc')
# boogvlak met archivolt
rake=Polygon([(-BR,0),(BR,0),(BR,dakz(BR)-430),(0,dakz(0)-430),(-BR,dakz(BR)-430)]); ZP=7300; opn=rb(0,O,-10,ZP); achter=rb(0,LO,-10,ZP)
zet('Boogvlak',comp([pp(rake.difference(opn),YP,YP+450),pp(rake.difference(achter),YP+450,YA+300)]),G1+'/Loggia','stuc')
zet('Boogvlak - archivolt',comp([boogring(0,ZP,a,b,YP-y,YP) for a,b,y in((O,O+90,40),(O+90,O+130,75),(O+130,O+330,55),(O+330,O+390,95),(O+390,O+470,125),(O+470,O+510,70))]),G1+'/Loggia','stuc2')
q=[]; z=ZS-10; zz=[(ZS-10+blok*i,ZS-10+blok*(i+1)) for i in range(7)]; z1=ZB+20; zz+=[(z1+bh*i,z1+bh*(i+1)) for i in range(7)]
for a,b in zz: q.append(paar(pp(sbox(O,a+7,BR,b-7),YP-24,YP))); q.append(paar(box(O-22,O,YP-24,YP+450,a+7,b-7)))
zet('Boogvlak - rustica pijlers',comp(q),G1+'/Loggia','stuc'); zet('Boogvlak - sokkel pijlers',paar(comp([box(O-60,BR,YP-60,YP+450,0,ZS-90),box(O-30,BR,YP-30,YP+450,ZS-90,ZS-30)])),G1+'/Loggia','stuc2')
zet('Boogvlak - impost',paar(comp([box(O-e,BR,YP-e,YA,a,b) for a,b,e in((ZF-40,ZF,30),(ZF,ZF+30,55),(ZF+30,ZF+300,14),(ZF+300,ZF+340,50),(ZF+340,ZF+390,90),(ZF+390,ZF+430,60))])),G1+'/Loggia','stuc2')
t=blad((0,10900),math.pi/2,520,300,90)
for a,L,w in((.2,620,210),(.75,640,210),(1.15,560,190)): t+=blad((90,11080),a,L,w,70); t+=blad((-90,11080),math.pi-a,L,w,70)
t+=tak((230,11080),.05,1000,-.5,7,250,95); t+=spm(tak((230,11080),.05,1000,-.5,7,250,95)); t=[tuple((x,y+YP,z) for x,y,z in q) for q in t]; mesh('Boogvlak - bladornament',t,G1+'/Ornament','stuc2')
zet('Boogvlak - wapenschild',comp([pp(Polygon([(-300,11780),(300,11780),(320,11400),(200,11120),(0,10960),(-200,11120),(-320,11400)]),YP-120,YP),pp(Polygon([(-235,11715),(235,11715),(250,11410),(150,11180),(0,11040),(-150,11180),(-250,11410)]),YP-145,YP),pp(Polygon([(-150,10760),(150,10760),(190,11010),(-190,11010)]),YP-190,YP)]),G1+'/Ornament','stuc2')
# loggia: baksteen met speklagen
B0=[(4360,4560),(4960,5110),(5520,5670),(6080,6230),(6640,6790)]; bnd=uu([sbox(-9e3,a,9e3,b) for a,b in B0[1:]]); VX=(-2590,0,2590)
OP=[sbox(x-580,ZB,x+580,6700) for x in VX]; FR=[sbox(x-790,ZB,x+790,7000) for x in VX]
bovenraam=rond(0,ZI+60,2950).intersection(sbox(-3000,ZI+60,3000,11000)); vak=[sbox(-3000,0,-1830,12000),sbox(-760,0,760,12000),sbox(1830,0,3000,12000)]; BV=[bovenraam.intersection(v) for v in vak]
BG_=[rb(x,720,460,2500) for x in(-2050,0,2050)]
aw=achter.intersection(sbox(-4e3,0,4e3,12e3)); wand_=aw.difference(uu(OP+BV+BG_)); zet('Loggia - achterwand',pp(wand_,YA,YA+350),G1+'/Loggia','bakvoeg')
hoog=aw.intersection(sbox(-4e3,ZB,4e3,12e3)).difference(uu(FR+[b.buffer(150,join_style=2) for b in BV])).difference(sbox(-4e3,ZF-40,4e3,ZI+30)); bekleed(AS(YA),hoog.difference(bnd),RB('rood'),G1+'/Loggia')
zet('Loggia - speklagen',comp([pp(hoog.intersection(bnd),YA-14,YA+5)]+[paar(box(LO-14,LO+5,YP+450,YA,a,b)) for a,b in B0[1:]]),G1+'/Loggia','stuc2')
zij=sbox(YP+450,ZB,YA,ZF-40).difference(uu([sbox(0,a,9e3,b) for a,b in B0[1:]]))
bekleed((V(-LO,0,0),V(0,1,0),V(0,0,1),V(1,0,0)),zij,RB('rood'),G1+'/Loggia'); bekleed((V(LO,0,0),V(0,-1,0),V(0,0,1),V(-1,0,0)),shapely.affinity.scale(zij,-1,1,origin=(0,0)),RB('rood'),G1+'/Loggia')
nf=36
for i in range(nf):                                # gemetseld gewelf in 36 stroken
    a0,a1=math.pi*i/nf,math.pi*(i+1)/nf; p0,p1=V(LO*math.cos(a0),YP+450,ZP+LO*math.sin(a0)),V(LO*math.cos(a1),YP+450,ZP+LO*math.sin(a1)); v=(p1-p0); L=v.Length; v.normalize(); n=V(-math.cos((a0+a1)/2),0,-math.sin((a0+a1)/2)); u=V(0,1,0)
    if u.cross(v).dot(n)<0: u=V(0,-1,0); P=sbox(-(YA-YP-450),0,0,L)
    else: P=sbox(0,0,YA-YP-450,L)
    bekleed((p0,u,v,n),P,[(k*L/5,(k+1)*L/5,'rood') for k in range(5)],G1+'/Loggia')
zet('Loggia - lijst achterwand',comp([box(-LO,LO,YA-e,YA+5,a,b) for a,b,e in((ZF-40,ZF,30),(ZF,ZF+30,55),(ZF+30,ZF+300,14),(ZF+300,ZF+340,60),(ZF+340,ZF+390,95),(ZF+390,ZF+430,50))]+[box(x-800,x+800,YA-50,YA,ZF+30,ZF+300) for x in VX]),G1+'/Loggia','stuc2')
zet('Loggia - vensteromlijsting',comp([pp(f.intersection(sbox(-LO,0,LO,2e4)).difference(o),YA-60,YA+5) for f,o in zip(FR,OP)]+[pp(o.buffer(60,join_style=2).intersection(sbox(-LO,ZB,LO,2e4)).difference(o),YA-90,YA) for o in OP]+[pp(b.buffer(e,join_style=2).difference(b).intersection(sbox(-LO,ZI+60,LO,2e4)).intersection(aw),YA-y,YA+5) for b in BV for e,y in((150,45),(70,80))]),G1+'/Loggia','stuc2')
reeks('Loggia - consoles',konsole(150,820,110),[M_(x+f*690,YA-55,6990) for x in VX for f in(-1,1) if abs(x+f*690)<LO-90],G1+'/Loggia','stuc2')
def deurraam(x): return box(x-580,x+580,YA+110,YA+190,ZB,6700).cut([box(a,b,YA,YA+400,c,d) for a,b,c,d in((x-490,x-45,ZB+520,5930),(x+45,x+490,ZB+520,5930),(x-490,x+490,6040,6610))]).fuse([box(x-450,x-85,YA+96,YA+112,ZB+130,ZB+440),box(x+85,x+450,YA+96,YA+112,ZB+130,ZB+440)])
zet('Loggia - balkondeuren',comp([deurraam(x) for x in VX]),G1+'/Loggia','houtdonker'); zet('Loggia - bovenramen',comp([pp(b.difference(b.buffer(-85,join_style=2)),YA+110,YA+190) for b in BV]+[pp(b.intersection(uu([sbox(-4e3,8560,4e3,8620)]+[sbox(x-25,0,x+25,2e4) for x in(-2350,-380,380,2350)]+[rond(0,ZI+60,1700).difference(rond(0,ZI+60,1640)).intersection(sbox(-760,0,760,2e4))])),YA+120,YA+180) for b in BV]),G1+'/Loggia','houtdonker')
zet('Loggia - glas',comp([pp(uu([o.buffer(-40) for o in OP]+[b.buffer(-40) for b in BV]),YA+150,YA+153)]),G1+'/Loggia','glas'); zet('Loggia - kamer erachter',pp(Polygon([(-3380,ZB),(3380,ZB),(3380,10100),(0,12300),(-3380,10100)]),YA+500,YA+506),G1+'/Loggia','nacht')
def gordijn(x0,x1,z0,z1,y): n=max(8,int((x1-x0)/22)); f=lambda i:y+16*math.sin(i*1.9); xs=[x0+(x1-x0)*i/n for i in range(n+1)]; return Part.Face(Part.makePolygon([V(x,f(i),z0) for i,x in enumerate(xs)]+[V(x,f(i)+3,z0) for i,x in reversed(list(enumerate(xs)))]+[V(xs[0],f(0),z0)])).extrude(V(0,0,z1-z0))
zet('Loggia - gordijnen',comp([gordijn(a,b,ZB+100,6000,YA+240) for x in VX for a,b in((x-500,x-60),(x+60,x+500))]),G1+'/Loggia','gordijn')
# begane grond: kolommen, glazen luifelwand, vestibule
zet('Balkonvloer loggia',comp([box(-LO,LO,-60,YA,3760,3960),profiel([(-60,3760),(-60,3790),(-95,3815),(-95,3900),(-140,3930),(-160,3985),(-160,4060),(YA,4060),(YA,3760)],-O-150,O+150).cut(paar(box(O-20,O+500,YP-30,2e3,3e3,5e3)))]),G1+'/Ingang','stuc2')
kol=comp([draai([(175,0),(175,40),(150,70),(150,110),(165,140),(120,190),(118,260),(150,330),(158,430),(140,560),(112,640),(120,665),(120,690),(92,720),(86,1650),(104,1665),(104,1700),(86,1720),(84,2380),(100,2395),(100,2425),(84,2440),(96,2520),(135,2590),(150,2610)]),box(-160,160,-160,160,2610,2680),box(-120,120,-330,330,2680,2750)]+[blad and Part.makeSphere(26,V(140*math.cos(a),140*math.sin(a),2560)) for a in np.arange(8)*math.pi/4])
reeks('IJzeren kolom',kol,[M_(x,260,1010) for x in(-1330,1330)],G1+'/Ingang','ijzer'); reeks('Kolomvoet',comp([box(-310,310,-310,310,0,930),box(-330,330,-330,330,930,970),box(-285,285,-285,285,970,1012),box(-330,330,-330,330,0,460)]),[M_(x,260,0) for x in(-1330,1330)],G1+'/Ingang','hardsteen')
bays=[(-O,-1440),(-1220,1220),(1440,O)]; sch=[]; gls=[]
for a,b in bays:
    n=3 if b-a<2000 else 4; sch+=[box(a,b,220,300,2480,2600),box(a,b,205,315,2600,2640),box(a,b,220,300,3700,3760)]+[box(a+(b-a)*i/n-22,a+(b-a)*i/n+22,230,290,2640,3700) for i in range(n+1)]; gls.append(box(a,b,258,261,2640,3700))
zet('Bovenlichten entree',comp(sch),G1+'/Ingang','houtdonker')
D_=YP+640; pui=[]
def deur(x0,x1,n):
    w=(x1-x0)/n; r=[]
    for i in range(n):
        a,b=x0+i*w+6,x0+(i+1)*w-6; r.append(box(a,b,D_,D_+55,480,2460).cut([box(a+110,b-110,D_-9,D_+99,1580,2340),box(a+110,b-110,D_-9,D_+99,1210,1520)])); m=(a+b)/2; r+=[box(m-16,m+16,D_+5,D_+50,1210,2340),box(a+130,b-130,D_-14,D_+1,600,1130)]+[pp(rb(m+f*(b-a)*.17,(b-a)*.12,650,900),D_-24,D_-13) for f in(-1,1)]; gls.append(box(a+90,b-90,D_+26,D_+29,1190,2360))
    return r
for a,b in bays:
    if a<-2e3 or a>1e3: pui+=[box(a-300 if a<0 else a-110,a+260 if a<0 else a+150,D_-20,D_+75,460,2600),box(b-150 if a<0 else b-260,b+110 if a<0 else b+300,D_-20,D_+75,460,2600)]+deur(a+260 if a<0 else a+150,b-150 if a<0 else b-260,1)
    else: pui+=[box(a-110,a+330,D_-20,D_+75,460,2600),box(b-330,b+110,D_-20,D_+75,460,2600)]+deur(a+330,b-330,2)
pui+=[box(-LO,LO,D_-20,D_+75,2480,2640),box(-LO,LO,D_-20,D_+75,2640,3760).cut([box(-LO+80+i*560,-LO+560+i*560,D_-50,D_+99,2700,3700) for i in range(12)])]; gls.append(box(-LO+50,LO-50,D_+26,D_+29,2680,3720))
zet('Vestibulepui',comp(pui),G1+'/Ingang','houtdonker'); zet('Entree - glas',comp(gls),G1+'/Ingang','glas'); zet('Vestibule - vloer',box(-LO,LO,YP+100,YA+300,0,460),G1+'/Ingang','hardsteen')
zet('Vestibule - binnenbogen',comp([boogring(x,2500,720,900,YA-50,YA) for x in(-2050,0,2050)]+[paar(box(e,e+180,YA-50,YA,460,2500)) for e in(720,1150,2770)]),G1+'/Ingang','stuc2'); zet('Vestibule - binnendeuren',comp([pp(rb(x,720,460,2500).difference(uu([rb(x+f*330,230,1300,2450) for f in(-1,1)])),YA+120,YA+180) for x in(-2050,0,2050)]),G1+'/Ingang','houtdonker'); zet('Vestibule - donkere zaal',box(-2900,2900,YA+400,YA+406,460,3400),G1+'/Ingang','nacht')
zet('Stoep entree',comp([box(-O+60,O-60,100,YP+110,0,460),box(-O+40,O-40,-180,100,0,300),box(-O-20,O+20,-480,-180,0,140)]),G1+'/Ingang','hardsteen')
# balkons torens en hekken
bp_=[(3930,3965,790),(3965,4030,860),(4030,4100,920)]; zet('Balkonplaten torens',paar(comp([box(C-1180+(920-e),C+1180-(920-e),-e,0,a,b) for a,b,e in bp_])),G1+'/Balkons','stuc2')
def hekpaneel(L):                                  # 1 paneel siersmeedwerk 700 hoog
    r=140; return comp([box(0,L,-12,12,680,712),box(0,L,-9,9,560,576),box(0,L,-9,9,60,78)]+[box(x-7,x+7,-7,7,0,690) for x in(0,L)]+sum([krul(L/2+e*L*.22,215,L*.18,(0 if e<0 else math.pi),(0 if e<0 else math.pi)-e*4.9,0,6) for e in(-1,1)],[])+sum([krul(L/2+e*L*.2,430,L*.15,(0 if e<0 else math.pi),(0 if e<0 else math.pi)+e*4.9,0,6) for e in(-1,1)],[])+[buis((L/2,0,70),(L/2,0,560),7),Part.makeSphere(22,V(L/2,0,320))]+krul(L/2,618,40,0,2*math.pi,0,5,12)+krul(L*.12,618,34,0,2*math.pi,0,5,10)+krul(L*.88,618,34,0,2*math.pi,0,5,10))
rot=lambda x,y,z,g:M_(x,y,z)*App.Placement(V(),App.Rotation(V(0,0,1),g)).toMatrix(); PL=[]; n=6; lb=2280/n
for e in(-1,1): PL+=[M_(e*C-1140+i*lb,-880,4100) for i in range(n)]+[rot(e*C+f*1140,-880+j*400,4100,90) for f in(-1,1) for j in(0,1)]
lh=(2*O+160)/16; reeks('Balkonhek torens',hekpaneel(380),PL,G1+'/Balkons','ijzer'); reeks('Balkonhek loggia',hekpaneel(lh),[M_(-O-80+i*lh,-110,ZB) for i in range(16)],G1+'/Balkons','ijzer')
reeks('Balkonhek - stijl',comp([buis((0,0,0),(0,0,1050),22),draai([(40,1050),(46,1090),(20,1140),(28,1170),(6,1290)]),draai([(55,0),(55,40),(28,80)])]),[M_(x,-110,ZB) for x in(-O-80,-1330,1330,O+80)]+[M_(e*C+f*1140,-880,4100) for e in(-1,1) for f in(-1,1)],G1+'/Balkons','ijzer')
zet('Bloembakken',comp([box(x-600,x+600,-60,130,ZB+60,ZB+230) for x in(-2400,0,2400)]),G1+'/Balkons','houtdonker'); reeks('Booglampen onder balkon',comp([buis((0,0,0),(0,-320,40),11),Part.makeCone(130,40,100,V(0,-330,-70)),Part.makeSphere(45,V(0,-330,-70))]),[M_(x,-160,3880) for x in(-2900,-2000,300,2000,2900)],G1+'/Balkons','ijzer')
# hoofdkroonlijst torens en fronton
HK=[(9930,9990,30),(9990,10040,60),(10040,10130,45),(10130,10160,150),(10160,10290,400),(10290,10330,430),(10330,10390,500),(10390,10450,560),(10450,10470,540)]
kp=sbox(3560,-900,W+900,TB+50); kpS=kp.union(shapely.affinity.scale(kp,-1,1,origin=(0,0))); T2=sbox(3560,0,W,TB); T2S=T2.union(shapely.affinity.scale(T2,-1,1,origin=(0,0)))
zet('Kroonlijst torens',lijst(T2S,HK,kpS),G1+'/Lijsten','stuc2')
prf=[(0,-560),(-30,-560),(-60,-500),(-60,-440),(-45,-430),(-45,-340),(-150,-330),(-150,-300),(-400,-290),(-400,-170),(-430,-160),(-430,-130),(-500,-110),(-560,-50),(-560,0),(500,0),(500,-560)]
hoek=math.degrees(math.atan(HEL)); LR=5000; rk=profiel([(y+YP*0,z*.92) for y,z in prf],-200,LR); rk.rotate(V(0,0,0),V(0,1,0),hoek); rk.translate(V(0,0,NOKZ)); rk=rk.common(box(0,3590,-900,YP+600,9e3,14e3)); zet('Fronton - schuine lijst',paar(rk),G1+'/Lijsten','stuc2')
MODI=box(-62,62,-250,0,-105,0); mo=[M_(e*x,-140,10160) for e in(-1,1) for x in np.arange(3760,W+350,330)]+[rot(e*(W+140),y,10160,e*90) for e in(-1,1) for y in np.arange(200,TB,330)]
RK=lambda s,e,dy,dz:M_(e*s*math.cos(math.radians(hoek)),dy,NOKZ-s*math.sin(math.radians(hoek))+dz)*App.Placement(V(),App.Rotation(V(0,1,0),e*hoek)).toMatrix()
mo+=[RK(s,e,-140,-268/math.cos(math.radians(hoek))-10) for e in(-1,1) for s in np.arange(260,4150,330)]
reeks('Modillon',MODI,mo,G1+'/Lijsten','stuc2')
TD=box(-32,32,-52,0,-85,0); td=[M_(e*x,-45,10125) for e in(-1,1) for x in np.arange(3700,W+30,110)]+[rot(e*(W+45),y,10125,e*90) for e in(-1,1) for y in np.arange(0,TB,110)]+[RK(s,e,-45,-318/math.cos(math.radians(hoek))-8) for e in(-1,1) for s in np.arange(120,4200,110)]
reeks('Tandlijst',TD,td,G1+'/Lijsten','stuc2')
zet('Torendaken - zink',paar(box(3500,W+520,-520,TB+80,10465,10500)),G4,'zink')
zet('Fronton - nokbekroning',comp([box(-260,260,-420,420,NOKZ-60,NOKZ+160),box(-200,200,-340,340,NOKZ+160,NOKZ+330),draai([(120,NOKZ+330),(150,NOKZ+420),(70,NOKZ+500),(95,NOKZ+580),(0,NOKZ+760)])]),G1+'/Ornament','stuc2')
log('middendeel')
# ================================================================ 2. vleugels (rechts getekend, links gespiegeld)
DO=[sbox(x-R_,ZT,x+R_,3560) for x in AX]; LU=[rond(x,ZB,R_).intersection(sbox(0,ZB,2e4,1e4)) for x in AX]
front=sbox(W,0,XW,ZW-350).difference(uu(DO+LU)); zet('Vleugels - voorgevel',paar(pp(front,S,S+350)),G2+'/Gevel','stuc')
q=[]; zb_=(3560-ZT-190)/6
for i in range(6):
    z=ZT+190+zb_*i; P=sbox(W,z+7,XW+20,z+zb_-7).difference(uu([d.buffer(110,join_style=2) for d in DO])); q.append(pp(P,S-22,S))
zet('Vleugels - rustica',paar(comp(q)),G2+'/Gevel','stuc'); zet('Vleugels - plint',paar(pp(sbox(W,0,XW+45,ZT+170).difference(uu([d.buffer(40) for d in DO])),S-45,S)),G2+'/Gevel','stuc2')
VQ=sbox(W,S,XW,S+WD); kw=sbox(W,0,XW+900,S+340); zet('Vleugels - cordonlijst',paar(lijst(VQ,[(3810,3850,35),(3850,3960,70),(3960,4010,110),(4010,ZB,60)],kw)),G2+'/Lijsten','stuc2')
zet('Vleugels - fries en architraaf',paar(comp([lijst(VQ,[(5770,5800,30),(5800,5840,60)],kw)])),G2+'/Lijsten','stuc2')
zet('Vleugels - kroonlijst',paar(lijst(VQ,[(6330,6370,30),(6370,6450,45),(6450,6475,130),(6475,6570,360),(6570,6600,390),(6600,6660,470),(6660,6730,540),(6730,6748,520)],sbox(W,0,XW+900,S+WD+900))),G2+'/Lijsten','stuc2')
reeks('Vleugels - modillon',box(-50,50,-210,0,-85,0),[M_(e*x,S-120,6475) for e in(-1,1) for x in np.arange(W+180,XW+330,300)],G2+'/Lijsten','stuc2'); reeks('Vleugels - tandlijst',box(-28,28,-42,0,-70,0),[M_(e*x,S-42,6445) for e in(-1,1) for x in np.arange(W+40,XW+40,96)],G2+'/Lijsten','stuc2')
kx=[6760,9880,10400,13620,14140,17390,17760]; reeks('Vleugels - consoles',konsole(210,780,270),[M_(e*x,S-20,6400) for e in(-1,1) for x in kx],G2+'/Ornament','stuc2')
zet('Vleugels - archivolten',paar(comp([boogring(x,ZB,a,b,S-y,S) for x in AX for a,b,y in((R_,R_+70,35),(R_+70,R_+110,70),(R_+110,R_+260,50),(R_+260,R_+310,85),(R_+310,R_+390,120),(R_+390,R_+420,60))])),G2+'/Ornament','stuc2')
SS=comp([pp(Polygon([(-95,ZB+R_-20),(95,ZB+R_-20),(165,ZB+R_+480),(-165,ZB+R_+480)]),-170,0),box(-195,195,-200,0,ZB+R_+480,ZB+R_+540)]); reeks('Vleugels - sluitsteen',SS,[M_(e*x,S,0) for e in(-1,1) for x in AX],G2+'/Ornament','stuc2')
t=[]                                              # palmet op de sluitsteen
for a,L in((math.pi/2,330),(1.05,320),(.55,300),(.1,260)): t+=blad((0,ZB+R_+530),a,L,110,50,20)+(blad((0,ZB+R_+530),math.pi-a,L,110,50,20) if a<1.5 else [])
t+=tak((60,ZB+R_+470),-.10,620,-.45,5,170,66,30); t+=spm(tak((60,ZB+R_+470),-.10,620,-.45,5,170,66,30)); mesh('Vleugels - palmet sluitsteen',t,G2+'/Ornament','stuc2',[M_(e*x,S-30,0) for e in(-1,1) for x in AX])
# lier in lauwerkrans met uitwaaierende takken
t=[]
for i in range(22):
    a=2*math.pi*i/22; x,z=250*math.cos(a),4900+400*math.sin(a); t+=blad((x,z),a+math.pi/2+(.35 if i%2 else -.35),190,78,42,6*(i%2)); 
    if i%3==0: t+=bolk((x,-34,z),22)
t+=tak((90,5270),.80,760,-.65,7,230,88)+spm(tak((90,5270),.80,760,-.65,7,230,88))+blad((0,5240),math.pi/2,330,150,60)
for e in(-1,1): t+=blad((0,4500),math.pi/2+e*1.9,300,110,36)+blad((e*30,4500),math.pi/2+e*2.6,260,90,36)
t+=bolk((0,-30,4500),55); mk=[M_(e*(a+b)/2,S,0) for e in(-1,1) for a,b in zip(AX,AX[1:])]; mesh('Lauwerkrans',t,G2+'/Ornament','stuc2',mk)
lier=comp([pp(shapely.Point(0,0).buffer(1).intersection(sbox(-1,-1,1,1)) and shapely.affinity.scale(rond(0,4900,1),235,385,origin=(0,4900)),-10,2),box(-120,120,-45,0,4640,4690),box(-85,85,-50,0,4690,4725),box(-135,135,-42,0,5075,5100)]+[buis((-54+i*36,-30,4720),(-54+i*36,-30,5080),5) for i in range(4)]+[buis((e*a,-28,z0),(e*b,-28,z1),17) for e in(-1,1) for (a,z0),(b,z1) in zip([(75,4720),(125,4800),(118,4890),(80,4960),(85,5040),(130,5110)],[(125,4800),(118,4890),(80,4960),(85,5040),(130,5110),(160,5095)])]); reeks('Lier',lier,mk,G2+'/Ornament','stuc2')
t=tak((17560,4600),2.0,1050,.55,8,230,90); t2=tak((6790,4600),1.15,900,-.45,7,220,85); mesh('Lauwertakken vleugeleinden',[tuple((x,y+S,z) for x,y,z in q) for q in t+t2+spm(t+t2)],G2+'/Ornament','stuc2')
# segmentvormig fronton boven de middelste boog
sg=lambda r0,r1:(rond(AX[1],ZW-2350,r1).difference(rond(AX[1],ZW-2350,r0) if r0 else Polygon())).intersection(sbox(0,ZW-20,2e4,1e4)); zet('Vleugels - segmentfronton',paar(comp([pp(sg(0,2700),S-60,S+500),pp(sg(2700,2790),S-260,S+500),pp(sg(2790,2880),S-420,S+500),pp(sg(2880,2990),S-540,S+500)])),G2+'/Ornament','stuc2')
t=blad((0,6900),math.pi/2,330,240,60)
for a in(.15,.6,1.05): t+=blad((60,6900),a,560,150,50); t+=blad((-60,6900),math.pi-a,560,150,50)
mesh('Vleugels - schelp in fronton',t,G2+'/Ornament','stuc2',[M_(e*AX[1],S-60,0) for e in(-1,1)])
# puien en lunetten
def pui4(x):
    w=2*R_; y0=S+150; q=[box(x-R_,x+R_,y0,y0+90,ZT,3560).cut([box(a,b,y0-9,y0+199,ZT,3440) for a,b in((x-R_+70,x-R_+420),(x-R_+520,x+R_-520),(x+R_-420,x+R_-70))])]; g=[]
    for a,b in((x-R_+70,x-R_+420),(x-R_+520,x-4),(x+4,x+R_-520),(x+R_-420,x+R_-70)):
        s=95 if b-a>400 else 60; q+=[box(a,b,y0+18,y0+72,ZT+30,3440).cut(box(a+s,b-s,y0-9,y0+99,ZT+720,3340)),box(a+s+15,b-s-15,y0+8,y0+20,ZT+140,ZT+610),box(a+s+55,b-s-55,y0,y0+20,ZT+185,ZT+565)]; g.append(box(a+s-20,b-s+20,y0+44,y0+47,ZT+700,3360))
    return comp(q),comp(g),comp([gordijn(x-R_+90,x-R_+400,ZT+740,2620,y0+140),gordijn(x-R_+540,x-20,ZT+740,2620,y0+140),gordijn(x+20,x+R_-540,ZT+740,2620,y0+140),gordijn(x+R_-400,x+R_-90,ZT+740,2620,y0+140)])
P4,G4_,C4=pui4(0); mv=[M_(e*x,0,0) for e in(-1,1) for x in AX]; reeks('Terraspui',P4,mv,G2+'/Vensters','houtdonker'); reeks('Terraspui - glas',G4_,mv,G2+'/Vensters','glas'); reeks('Terraspui - gordijnen',C4,mv,G2+'/Vensters','gordijn')
hr=lambda r0,r1:rond(0,ZB,r1).difference(rond(0,ZB,r0)).intersection(sbox(-2e3,ZB,2e3,1e4)); lun=[hr(1055,R_),hr(560,660),sbox(-R_,ZB,R_,ZB+75)]; sp_=[ln([(610*math.cos(a),ZB+610*math.sin(a)),(1090*math.cos(a),ZB+1090*math.sin(a))]).buffer(24,cap_style=2) for a in(.0,math.pi/4,math.pi/2,3*math.pi/4,math.pi)]
reeks('Lunetvenster',comp([pp(p,S+130,S+210) for p in lun]+[pp(p,S+140,S+200) for p in sp_]+[pp(sbox(-24,ZB,24,ZB+600),S+150,S+190)]),mv,G2+'/Vensters','houtdonker'); reeks('Lunetvenster - glas',pp(rond(0,ZB,1100).intersection(sbox(-2e3,ZB+20,2e3,1e4)),S+168,S+171),mv,G2+'/Vensters','glas')
reeks('Lunetvenster - vitrage',comp([gordijn(-540,540,ZB+90,ZB+360,S+250)]),mv,G2+'/Vensters','gordijn'); zet('Vleugels - zaal erachter',paar(box(W+100,XW-300,S+1500,S+1506,ZT,5900)),G2+'/Vensters','nacht'); zet('Vleugels - vloer en plafond',paar(comp([box(W,XW-300,S+100,S+1500,ZT-60,ZT),box(W,XW-300,S+350,S+1500,5900,5950)])),G2+'/Vensters','houtdonker')
# luifel met geschulpte rand
y0,z0_,z1_=0,3420,3790; LE=XW-60; n=int((LE-W-40)/76); golf=[]
for i in range(n*4+1): golf.append((W+40+i*19,z0_+14*math.cos(i*math.pi/2)))
P=Polygon(golf+[(x,z+7) for x,z in golf[::-1]]); f=pp(P,0,S+20); sk=App.Matrix(1,0,0,0, 0,1,0,0, 0,(z1_-z0_)/S,1,0, 0,0,0,1); zet('Luifel - golfplaat',paar(f.transformGeometry(sk)),G2+'/Luifel','zink')
schp=uu([Polygon([(x-125,3400),(x-125,3270),(x-95,3225),(x-60,3240),(x-35,3195),(x,3165),(x+35,3195),(x+60,3240),(x+95,3225),(x+125,3270),(x+125,3400)]).difference(rond(x,3290,24)) for x in np.arange(W+170,LE,250)]); zet('Luifel - geschulpte rand',paar(comp([pp(schp,-22,0),box(W+40,LE,-45,10,3380,3425)])),G2+'/Luifel','stuc2')
zet('Luifel - spanten',paar(comp([staaf((x,20,3375),(x,S,3745),60,90) for x in(W+90,8250,10130,12010,13870,15740,LE-60)]+[box(W+40,LE,0,70,3290,3380)])),G2+'/Luifel','houtdonker')
lk=comp([draai([(78,0),(78,60),(60,90),(74,180),(60,300),(42,340),(50,370),(36,400),(32,1500),(42,1520),(32,1540),(30,2050),(52,2090),(56,2130),(56,2190)])]+[buis((e*30,0,1750+90*i),(e*(60+70*i),0,1900+100*i),9) for e in(-1,1) for i in range(3)]); reeks('Luifelkolom',lk,[M_(e*x,95,ZT+130) for e in(-1,1) for x in(10130,13870,LE-90)],G2+'/Luifel','ijzer'); reeks('Luifelkolom - voet',comp([box(-130,130,-130,130,0,110),box(-105,105,-105,105,110,135)]),[M_(e*x,95,ZT) for e in(-1,1) for x in(10130,13870,LE-90)],G2+'/Luifel','hardsteen')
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
for e,nm in((1,'rechts'),(-1,'links')):
    a,b=((XW,S+350),(XW,Y1)); ops=[(u,ZT+450,1150,2700,1) for u in(1900,4600,7300)]; A_,B_=((e*XW,S+350),(e*XW,Y1)); A_,B_=(A_,B_) if e>0 else (B_,A_); bakmuur('Zijgevel '+nm,A_,B_,6500,ops,G2+'/Zij- en achtergevels')
    zet('Zijgevel %s - gepleisterde hoek'%nm,box(min(e*(XW-300),e*(XW+12)),max(e*(XW-300),e*(XW+12)),S+8,S+380,0,6400),G2+'/Zij- en achtergevels','stuc')
    A_,B_=((XW,Y1),(HB,Y1)) if e>0 else ((-HB,Y1),(-XW,Y1)); ops=[(u,ZT+450,1150,2700,1) for u in(1700,5000,8300)]; bakmuur('Achtergevel vleugel '+nm,A_,B_,6500,ops,G2+'/Zij- en achtergevels')
log('vleugels')
# ================================================================ 3. grote zaal [K omvang, A indeling]
ZE=dakz(HB)-120; yz=[Y1+1900+i*(HD-Y1-3800)/3 for i in range(4)]
for e,nm in((1,'rechts'),(-1,'links')):
    A_,B_=((HB,Y1),(HB,HD)) if e>0 else ((-HB,HD),(-HB,Y1)); L=HD-Y1; ops=[((y-Y1) if e>0 else HD-y,2700,1700,3400,1) for y in yz]; M,_=bakmuur('Zaal - zijgevel '+nm,A_,B_,ZE,ops,G3,sil=None)
    li=[]; mu=[(yz[i]+yz[i+1])/2 for i in range(3)]+[Y1+300,HD-300]
    for y in mu: x=min(e*HB,e*(HB+130)),max(e*HB,e*(HB+130)); li.append(box(*x,y-300,y+300,0,ZE-420)); bekleed((V(e*(HB+130),y-e*300,0),V(0,e,0),V(0,0,1),V(e,0,0)),sbox(0,0,600,ZE-430),RB('bak'),G3); [bekleed((V(e*HB,y+f*300,0),V(e,0,0),V(0,0,1),V(0,f,0)),sbox(0,0,130,ZE-430),RB('bak'),G3) if e*f<0 else bekleed((V(e*(HB+130),y+f*300,0),V(-e,0,0),V(0,0,1),V(0,f,0)),sbox(0,0,130,ZE-430),RB('bak'),G3) for f in(-1,1)]
    zet('Zaal - lisenen '+nm,comp(li),G3,'bakvoeg')
zq=sbox(-HB,TB,HB,HD); zk_=uu([sbox(HB-50,Y1+100,HB+900,HD+900),sbox(-HB-900,Y1+100,-HB+50,HD+900)]).difference(sbox(-HB-40,HD,HB+40,HD+950)); zet('Zaal - gootlijst',lijst(zq,[(ZE-420,ZE-360,150),(ZE-360,ZE-180,140),(ZE-180,ZE-140,200),(ZE-140,ZE-40,300),(ZE-40,ZE+30,360)],zk_),G3,'stuc2'); reeks('Zaal - tandlijst',box(-45,45,-90,0,-110,0),[rot(e*(HB+140),y,ZE-190,e*90) for e in(-1,1) for y in np.arange(Y1+260,HD-100,190)],G3,'stuc2')
sil=[(0,0),(2*HB,0),(2*HB,ZE),(HB,dakz(0)+0),(0,ZE)]; bakmuur('Zaal - achtergevel',(HB,HD),(-HB,HD),0,[(HB-4700,2700,1300,2900,1),(HB+4700,2700,1300,2900,1),(HB,300,2400,3300,1),(HB-1500,6600,900,1900,1),(HB+1500,6600,900,1900,1)],G3,sil=sil)
# voorste topgevel van de zaal boven de vleugeldaken [F: schuine lijst rechts van de toren]
for e in(-1,1): zet('Zaal - topgevel voor '+('rechts' if e>0 else 'links'),(lambda s:s if e>0 else spiegel(s))(pp(Polygon([(W-100,5e3),(HB,5e3),(HB,dakz(HB)+20),(W-100,dakz(W-100)+20)]),S+250,S+600)),G3,'stuc')
rk=comp([profiel(p,5900,10400) for p in([(-140,-180),(-140,-60),(-210,-30),(-210,70),(420,70),(420,-180)],)]); rk.rotate(V(0,0,0),V(0,1,0),hoek); rk.translate(V(0,S+260,NOKZ)); rk=rk.common(box(W-20,HB+430,0,TB+400,4e3,14e3)); zet('Zaal - dekstuk topgevel',paar(rk),G3,'stuc2')
log('zaal')
# ================================================================ 4. daken
m=lambda v:v/1000; hb=8.42; h0=[([(-hb,m(TB)-.05),(hb,m(TB)-.05),(hb,m(HD)-.04),(-hb,m(HD)-.04)],[(0,0,m(NOKZ),HEL,0),(0,0,m(NOKZ),-HEL,0)])]
x0,x1,ya,yb=6.6,m(XW)+.5,m(S)-.5,m(Y1)+.35; ym=(ya+yb)/2; tz=(8.38-6.74)/(ym-ya); vl=lambda e:([(e*x0,ya),(e*x1,ya),(e*x1,yb),(e*x0,yb)][::e],[(0,ya,6.74,0,tz),(0,yb,6.74,0,-tz),(e*x1,0,6.74,-e*tz,0)])
dakunie('Dakschilden',h0+[vl(1),vl(-1)],6.70,'ruit',G4)
zet('Dakschild voor',paar(pp(Polygon([(0,NOKZ),(3560,dakz(3560)),(3560,dakz(3560)-140),(0,NOKZ-140)]),YP-200,TB-30)),G4,'pan')
for e in(-1,1):                                    # leien op het voorste dakdeel, boven de loggia
    n=V(e*HEL,0,1); n.normalize(); u=V(0,0,1).cross(n); u.normalize(); L=TB-50-(YP-200); bekleed((V(e*3560,YP-200 if u.y>0 else TB-50,dakz(3560)),u,n.cross(u),n),sbox(0,0,L,3560*math.hypot(1,HEL)),DAKRIJ['ruit'],G4)
NK=[((0,-.05,m(NOKZ)),(0,m(HD)+.12,m(NOKZ)))]+[p for e in(-1,1) for p in(((e*6.7,ym,8.38),(e*(x1-(ym-ya)),ym,8.38)),((e*x1,ya,6.74),(e*(x1-(ym-ya)),ym,8.38)),((e*x1,yb,6.74),(e*(x1-(ym-ya)),ym,8.38)))]
zet('Vorsten - zink',comp([buis([1000*v for v in a],[1000*v for v in b],62) for a,b in NK]),G4,'zink'); zet('Achtergevel zaal - windveren',(lambda s:paar(s))((lambda s:(s.rotate(V(0,0,0),V(0,1,0),hoek),s.translate(V(0,HD+60,NOKZ)),s.common(box(0,HB+420,HD-50,HD+400,4e3,14e3)))[2])(box(-300,LR*2.2,0,60,-330,20))),G4,'stuc2')
def schst(x,y,b,d,z0,z1):
    zet('Schoorsteen %.0f %.0f'%(x/100,y/100),comp([box(x-b,x+b,y-d,y+d,z0,z1),box(x-b-60,x+b+60,y-d-60,y+d+60,z1-420,z1-300),box(x-b-80,x+b+80,y-d-80,y+d+80,z1,z1+90)]),G4,'bakvoeg')
    for o,u,n,L in((V(x-b,y-d,0),V(1,0,0),V(0,-1,0),2*b),(V(x+b,y-d,0),V(0,1,0),V(1,0,0),2*d),(V(x+b,y+d,0),V(-1,0,0),V(0,1,0),2*b),(V(x-b,y+d,0),V(0,-1,0),V(-1,0,0),2*d)): bekleed((o,u,V(0,0,1),n),sbox(0,z0,L,z1-420),RB('bak'),G4); bekleed((o,u,V(0,0,1),n),sbox(0,z1-300,L,z1),RB('bak'),G4)
    reeks('Schoorsteenpot %.0f %.0f'%(x/100,y/100),draai([(120,0),(105,250),(125,260),(125,320)]),[M_(x+f*b*.5,y,z1+90) for f in(-1,1)],G4,'pot')
schst(12830,6900,380,300,7600,9150); schst(-13600,6900,380,300,7600,9150); schst(-3000,20500,330,330,10200,13400); schst(3000,20500,330,330,10200,13400)
reeks('Ventilatiekap nok',comp([box(-260,260,-260,260,-200,350),veelvlak([[(-340,-340,350),(340,-340,350),(340,340,350),(-340,340,350)],[(-340,-340,350),(340,-340,350),(0,0,620)],[(340,-340,350),(340,340,350),(0,0,620)],[(340,340,350),(-340,340,350),(0,0,620)],[(-340,340,350),(-340,-340,350),(0,0,620)]])]),[M_(0,y,NOKZ) for y in(9000,15000,21500)],G4,'zink')
reeks('Regenpijp',comp([buis((0,-70,60),(0,-70,6350),45)]+[Part.makeCylinder(54,60,V(0,-70,z)) for z in(300,2300,4300,6200)]),[rot(e*XW,S+600,0,e*90) for e in(-1,1)]+[rot(e*XW,Y1-400,0,e*90) for e in(-1,1)],G4,'zink')
# ================================================================ 5. bordessen en terras
q=[box(W,XW+200,-100,S,0,ZT-60),box(W-10,XW+240,-150,S,ZT-60,ZT)]; trp=lambda x0,x1,n,y0,z1,d:[box(x0,x1,y0-d*(i+1),y0,0,z1-(z1/(n+1))*(i+1)) for i in range(n)]
zet('Bordes links',spiegel(comp(q)),G5,'stuc'); zet('Trap links',spiegel(comp(trp(10560,13440,5,-100,ZT,310))),G5,'hardsteen'); wg=lambda x:comp([veelvlak([[(x,-100,0),(x,-1950,0),(x,-1950,160),(x,-100,ZT)],[(x+320,-100,0),(x+320,-1950,0),(x+320,-1950,160),(x+320,-100,ZT)],[(x,-100,0),(x+320,-100,0),(x+320,-1950,0),(x,-1950,0)],[(x,-1950,0),(x+320,-1950,0),(x+320,-1950,160),(x,-1950,160)],[(x,-1950,160),(x+320,-1950,160),(x+320,-100,ZT),(x,-100,ZT)],[(x,-100,0),(x+320,-100,0),(x+320,-100,ZT),(x,-100,ZT)]]),box(x-30,x+350,-2250,-1850,0,330),staaf((x+160,-1900,190),(x+160,-90,ZT+30),70,380)]); zet('Trapwangen links',spiegel(comp([wg(10240),wg(13440)])),G5,'hardsteen')
zet('Bordes rechts',comp([box(W,XW+200,-100,S,0,ZT-60),box(W-10,XW+240,-150,S,ZT-60,ZT)]),G5,'hardsteen'); PH=280; zet('Trap rechts',comp([box(W+60-14*i,XW+170-18*i,-100-330*(i+1),-100,0,ZT-(ZT-PH)/4*(i+1)) for i in range(3)]),G5,'hardsteen')
PT=Polygon([(7000,-1000),(18600,-1000),(22900,-14600),(22000,-15000),(8000,-11500),(7300,-11000)]); zet('Terras - tegels',plan(PT,-60,PH),G5,'trottoir'); zet('Terras - treden',comp([plan(PT.buffer(d,join_style=2).difference(PT.buffer(d-300,join_style=2)).difference(sbox(0,-1010,3e4,5e3)),-60,z) for d,z in((20,PH+4),(340,190),(660,95))]),G5,'hardsteen')
zet('Voorplein - tegels',plan(sbox(-19000,-4500,7600,1000).difference(PT.buffer(680,join_style=2)).difference(sbox(-W,0,W,3e3)).difference(sbox(-XW-200,-100,-W,3e3)),-200,-4),G5,'trottoir')
pad=ln([(-3500,-4000),(1500,-10500),(9000,-17500),(17500,-22500),(27000,-25500),(40000,-26500)]).buffer(1300,cap_style=2); zet('Tuinpad - tegels',plan(shapely.Polygon(shapely.simplify(pad,20).exterior).difference(PT.buffer(680,join_style=2)).difference(sbox(-19000,-4500,7600,1000)),-200,-6),G5,'trottoir')
# ================================================================ 6. straatmeubilair [F]
lan=comp([draai([(150,-100),(150,1500),(120,1580),(105,3600),(125,3620),(125,3700),(90,3740),(90,3800)]),buis((-420,0,3550),(420,0,3550),16),Part.makeSphere(30,V(-430,0,3550)),Part.makeSphere(30,V(430,0,3550)),draai([(150,3800),(150,3860)]),Part.makeCone(330,110,220,V(0,0,5010)),Part.makeCylinder(330,40,V(0,0,4970))]); ML=[M_(18360,-26190,0),M_(-16000,-20000,0)]; kl_=lambda s:(lambda q:(q.scale(.6),q)[1])(s.copy())
reeks('Lantaarn',kl_(lan),ML,G6,'ijzer'); reeks('Lantaarn - buizen',kl_(comp([buis((190*math.cos(a),190*math.sin(a),3860),(190*math.cos(a),190*math.sin(a),4970),32) for a in np.arange(6)*math.pi/3])),ML,G6,'lamp')
for x in(-3680,8250+1880): pass
zet('Bordje tapvergunning',comp([box(3560-7100,3700-6960,YP-42,YP-24,1640,1880),box(9990,10270,S-40,S-22,2350,2540)]),G6,'emaille')
# ================================================================ bekleding naar meshes
tot=0
for (g_,k_),l in BUF.items(): t=np.concatenate([a.reshape(-1,3,3) for a in l]); mesh('%s - bekleding %s'%(g_.split('/')[-1],k_),t,g_,k_)
print(tot,'driehoeken bekleding/mesh')
opslaan()
