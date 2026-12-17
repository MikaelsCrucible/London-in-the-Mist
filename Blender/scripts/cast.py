# Local CC0 GLB reader (Mint). Explicit metre scaling, original UVs and normals.
import struct
def loadactor(key,name,height,clearance=.003):
 src=ROOT/'assets'/'cast';raw=(src/(name+'.glb')).read_bytes()
 h=20+struct.unpack_from('<I',raw,12)[0];g=json.loads(raw[20:h])
 def data(i):
  v=g['bufferViews'][i];a=h+8+v['byteOffset']
  return raw[a:a+v['byteLength']]
 def buf(i,d='f'):
  a=g['accessors'][i]
  return np.frombuffer(data(a['bufferView']),d,offset=a.get('byteOffset',0)).reshape(a['count'],-1)
 gl=g['meshes'][0]['primitives'][0];att=gl['attributes']
 co=buf(att['POSITION']);uv=buf(att['TEXCOORD_0']).copy();uv[:,1]=1-uv[:,1]
 n=buf(att['NORMAL'])
 pos=co[:,[2,0,1]].copy();pos[:,2]-=pos[:,2].min()
 pos*=height/pos[:,2].max();pos[:,2]+=clearance
 fi=buf(gl['indices'],'I' if g['accessors'][gl['indices']]['componentType']==5125 else 'H').reshape(-1,3)
 mesh=B.meshes.new('Londoner %02d'%key)
 mesh.from_pydata(pos.tolist(),[],fi.tolist());mesh.update()
 mesh.polygons.foreach_set('use_smooth',np.ones(len(fi),bool))
 mesh.normals_split_custom_set_from_vertices(n[:,[2,0,1]].tolist())
 loop=mesh.uv_layers.new(name='UVMap',do_init=False);loop.data.foreach_set('uv',uv[fi.ravel()].ravel())
 m=B.materials.new('Clothes • '+name);m.use_nodes=True;t=m.node_tree;bs=t.nodes['Principled BSDF'];bs.inputs['Roughness'].default_value=.61
 m.diffuse_color=(*rgb(['303843','635751','65362c','48424a','625347','b78228','a59885'][key%7]),1)
 for j in range(3):
  f=src/(name+'_'+('color','orm','normal')[j]+'.jpg')
  if not f.is_file():f.write_bytes(data(g['images'][g['textures'][j]['source']]['bufferView']))
  tex=t.nodes.new('ShaderNodeTexImage');tex.location=(-698,-482*j+100)
  im=B.images.load(str(f),check_existing=True);tex.image=im
  if j:
   im.colorspace_settings.name='Non-Color'
   if j==2:
    nm=t.nodes.new('ShaderNodeNormalMap');nm.location=(-318,-539);nm.inputs['Strength'].default_value=.58
    t.links.new(tex.outputs[0],nm.inputs['Color']);t.links.new(nm.outputs[0],bs.inputs['Normal'])
   else:
    sep=t.nodes.new('ShaderNodeSeparateColor');sep.location=(-321,-365)
    t.links.new(tex.outputs[0],sep.inputs[0]);t.links.new(sep.outputs[1],bs.inputs['Roughness'])
  else:t.links.new(tex.outputs[0],bs.inputs['Base Color'])
 mesh.materials.append(m);o=ob('Londoner %02d • '%key+name,mesh,parts);o['CC0']='https://mint.gg/free-3d-models/'+name;o.asset_mark()
 return o
cast=[loadactor(i,d['name'],[1.829,1.724,1.764,1.791,1.674,1.835,1.662,1.783,1.643,1.755,1.656,1.702,1.292,1.632,1.816,1.833][i]) for i,d in enumerate(json.loads((ROOT/'assets/cast/cast.json').read_text()))]

