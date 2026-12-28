"""Maakt lokaal/peperbus_grijs.npz: een vereenvoudigde Peperbus uit ~/Programming/peperbus, als grijze achtergrond (de kerk zelf komt uit 3DBAG, zie haal_buurt.py).
Draaien met de Blender-python: ~/.cache/klussen-render/bin/python scripts/peperbus_grijs.py [aantal driehoeken]. Maten in m, oorsprong = torenas, x = oost, y = noord."""
import bpy,bmesh,numpy as np,json,re,os,sys
R=os.path.dirname(os.path.abspath(__file__)); DOEL=int(sys.argv[1]) if len(sys.argv)>1 else 30000
d=np.load(os.path.expanduser('~/Programming/peperbus/renders/scene.npz')); meta=json.loads(str(d['meta']))
weg=re.compile(r'steen \d|Stenen|- lei \d|stenen \d|- bak \d|Leien koepel|naad|hoekkeper|klok|glas|Baluster|hogel|colonnet|baldakijn',re.I); V=[];F=[];n=0
for i,(q,k) in enumerate(meta):
    v,f,M=d['v%d'%i],d['f%d'%i],d['m%d'%i]
    if not len(f) or weg.search(q) or max(np.ptp(v,0))<700: continue
    for A in M: V.append((np.c_[v,np.ones(len(v))]@np.asarray(A).T)[:,:3]/1000); F.append(f+n); n+=len(v)
V=np.concatenate(V);F=np.concatenate(F); me=bpy.data.meshes.new('k'); me.from_pydata(V.tolist(),[],F.tolist()); o=bpy.data.objects.new('k',me); bpy.context.collection.objects.link(o)
b=bmesh.new(); b.from_mesh(me); bmesh.ops.remove_doubles(b,verts=b.verts,dist=.02); bmesh.ops.dissolve_degenerate(b,edges=b.edges,dist=.01); b.to_mesh(me); b.free(); n0=len(me.polygons)
m=o.modifiers.new('d','DECIMATE'); m.ratio=min(1,DOEL/n0); m.use_collapse_triangulate=True
e=o.evaluated_get(bpy.context.evaluated_depsgraph_get()).to_mesh(); e.calc_loop_triangles(); v=np.array([p.co for p in e.vertices],np.float32); f=np.array([t.vertices for t in e.loop_triangles],np.int32)
np.savez_compressed(R+'/lokaal/peperbus_grijs.npz',t=v[f]); print(n0,'->',len(f),v.min(0),v.max(0))
