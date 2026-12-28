"""Haalt de gebouwen rond het Thaliaplein (3DBAG lod 2.2) en hun bouwjaren (BAG) op en zet ze in modelassen in lokaal/buurt.npz. Panden van na 1962 vallen weg.
Modelassen: oorsprong RD 78771,9 / 390034,4, x langs de gevel (naar rechts gezien vanuit de tuin, richting Z), y het gebouw in (O). Plek en draaiing: de twee schuine tuinmuren van de plattegrond uit 1882 op de rooilijnen
van de Koevoetstraat en de straat aan de noordkant gelegd (de straten maken een hoek van 98 graden, de muren 99; restfout 0,2 m). De kaart van 1915 geeft dezelfde draaiing."""
import json,os,urllib.request,numpy as np,shapely
from concurrent.futures import ThreadPoolExecutor
from shapely.geometry import Polygon
R=os.path.dirname(os.path.abspath(__file__)); UA={'User-Agent':'building-model-script/1.0'}; get=lambda u:json.load(urllib.request.urlopen(urllib.request.Request(u,headers=UA),timeout=60))
def haal(b):
    u='https://api.3dbag.nl/collections/pand/items?bbox=%d,%d,%d,%d&limit=100'%b; uit={}
    while u:
        d=get(u)
        if 'metadata' not in d: break
        t=d['metadata']['transform']
        for f in d['features']:
            v=[[c*s+o for c,s,o in zip(p,t['scale'],t['translate'])] for p in f['vertices']]
            for i,o in f['CityObjects'].items():
                for g in o.get('geometry',[]):
                    if str(g['lod'])=='2.2': uit[i]=dict(id=i,v=v,b=g['boundaries'],sem=g['semantics'])
        u=next((l['href'] for l in d['links'] if l['rel']=='next'),None)
    return uit
if not os.path.exists(R+'/lokaal/buurt_3dbag.json'):
    vak=[(x,y,x+100,y+100) for x in range(78620,78920,100) for y in range(389880,390180,100)]; A={}
    with ThreadPoolExecutor(4) as p:
        for u in p.map(haal,vak): A.update(u)
    json.dump(list(A.values()),open(R+'/lokaal/buurt_3dbag.json','w'))
    json.dump(get('https://service.pdok.nl/lv/bag/wfs/v2_0?service=WFS&version=2.0.0&request=GetFeature&typeName=bag:pand&outputFormat=application/json&srsName=EPSG:28992&count=1000&bbox=78600,389860,78940,390200,EPSG:28992'),open(R+'/lokaal/bag_buurt.json','w'))
B=json.load(open(R+'/lokaal/buurt_3dbag.json')); F=json.load(open(R+'/lokaal/bag_buurt.json'))['features']; O=np.array([78771.9,390034.44]); ex=np.array([.2154,-.9765]); ey=np.array([.9765,.2154]); lok=lambda X,Y:((X-O[0])*ex[0]+(Y-O[1])*ex[1],(X-O[0])*ey[0]+(Y-O[1])*ey[1])
JONG={f['properties']['identificatie'] for f in F if f['properties']['bouwjaar']>1962}; eigen=Polygon([(-21.5,-10.5),(24,-10.5),(24,11.5),(24.8,14.1),(9.7,31.5),(4.5,39.5),(-4.5,39.5),(-9.7,31.5),(-24.8,14.1),(-21.5,11.5)]); D=[];K=[];I=[]; TOREN=np.array([78664.5,390067.]); z0=None
Z0=8.48; print(len(B),'delen, jong',len(JONG))   # maaiveld Thaliaplein, NAP + 8,48 m (AHN, mediaan)
for n,o in enumerate(B):
    if any(j in o['id'] for j in JONG): continue
    v=np.array(o['v']); x,y=lok(v[:,0],v[:,1]); P=np.c_[x,y,v[:,2]-Z0]
    if shapely.MultiPoint(P[:,:2]).convex_hull.intersection(eigen).area>25: print('overlapt',o['id']); continue
    b=o['b']; shells=b if isinstance(b[0][0][0],list) else [b]; vals=o['sem']['values']; vals=vals if isinstance(vals[0],list) else [vals]; sf=[q['type'] for q in o['sem']['surfaces']]
    for sh,va in zip(shells,vals):
        for f,si in zip(sh,va):
            t=sf[si] if si is not None else 'WallSurface'
            if t=='GroundSurface': continue
            if '0748100000009084' in o['id'] and np.abs(v[f[0]][:,:2]-TOREN).max()<8.6: continue      # het blok van de toren zelf
            a=P[f[0]]; nrm=sum(np.cross(a[i]-a[0],a[(i+1)%len(a)]-a[0]) for i in range(len(a))); L=np.linalg.norm(nrm)
            if L<1e-3: continue
            nrm=nrm/L; u=np.cross([0,0,1],nrm) if abs(nrm[2])<.99 else np.array([1.,0,0]); u=u/np.linalg.norm(u); w=np.cross(nrm,u); pr=lambda q:[((p-a[0])@u,(p-a[0])@w) for p in q]
            G=Polygon(pr(a),[pr(P[h]) for h in f[1:]]); G=G if G.is_valid else G.buffer(0)
            for g in getattr(G,'geoms',[G]):
                if g.geom_type!='Polygon' or g.area<.01: continue
                for d in shapely.constrained_delaunay_triangles(g).geoms:
                    c=np.array(shapely.geometry.polygon.orient(d).exterior.coords)[:3]; D.append([a[0]+q[0]*u+q[1]*w for q in c]); K.append(0 if t=='WallSurface' else 2 if nrm[2]>.96 else 1); I.append(n)
# de Peperbus: vereenvoudigd uit het eigen model (peperbus_grijs.py) in plaats van het blok uit 3DBAG. Torenas uit de hoogste punten van 3DBAG, 4 graden gedraaid t.o.v. het model
t_=np.load(R+'/lokaal/peperbus_grijs.npz')['t']; w_=np.radians(-4); X_=t_[...,0]*np.cos(w_)-t_[...,1]*np.sin(w_)+TOREN[0]; Y_=t_[...,0]*np.sin(w_)+t_[...,1]*np.cos(w_)+TOREN[1]
x_,y_=lok(X_,Y_); D+=np.stack([x_,y_,t_[...,2]+9-Z0],-1).tolist(); nz=np.cross(t_[:,1]-t_[:,0],t_[:,2]-t_[:,0]); nz=np.abs(nz[:,2])/np.maximum(np.linalg.norm(nz,axis=1),1e-9); K+=np.where((nz>.25)&(t_[...,2].mean(1)>45),1,0).tolist(); n+=1+n%2; I+=[n]*len(t_)
np.savez_compressed(R+'/lokaal/buurt.npz',t=np.array(D,np.float32),k=np.array(K,np.uint8),i=np.array(I,np.uint16)); print(len(D),'driehoeken')
