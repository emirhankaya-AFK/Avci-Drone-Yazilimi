"""Presentation markers only; does not define propulsion or mixer geometry."""
import base64,math,struct
def add_visual_motors(model):
 vertices=[];normals=[];indices=[]
 for i in range(24):
  a=i*math.tau/24;b=(i+1)*math.tau/24
  for z in [-.18,.18]:
   vertices.append([.30*math.cos(a),.30*math.sin(a),z]);normals.append([math.cos(a),math.sin(a),0])
  j=i*2;k=((i+1)%24)*2
  indices.extend([j,k,j+1,j+1,k,k+1])
 for z,normal in [(-.18,-1),(.18,1)]:
  c=len(vertices);vertices.append([0,0,z]);normals.append([0,0,normal])
  for i in range(25):
   a=i*math.tau/24;vertices.append([.30*math.cos(a),.30*math.sin(a),z]);normals.append([0,0,normal])
  for i in range(24):indices.extend([c,c+1+i,c+2+i])
 data=bytearray()
 def acc(values,kind,component):
  start=len(data);flat=[x for row in values for x in row] if kind=='VEC3' else values
  data.extend(struct.pack('<'+('f' if component==5126 else 'I')*len(flat),*flat))
  view=len(model['bufferViews']);model['bufferViews'].append({'buffer':len(model['buffers']),'byteOffset':start,'byteLength':len(data)-start})
  desc={'bufferView':view,'componentType':component,'count':len(values),'type':kind}
  if kind=='VEC3':desc.update(min=[min(v[j]for v in values)for j in range(3)],max=[max(v[j]for v in values)for j in range(3)])
  index=len(model['accessors']);model['accessors'].append(desc);return index
 pos=acc(vertices,'VEC3',5126);norm=acc(normals,'VEC3',5126);ind=acc(indices,'SCALAR',5125)
 model['buffers'].append({'byteLength':len(data),'uri':'data:application/octet-stream;base64,'+base64.b64encode(data).decode()})
 material=len(model['materials']);model['materials'].append({'name':'Temsili motor, olculendirilmemistir','pbrMetallicRoughness':{'baseColorFactor':[1,.63,.1,1],'metallicFactor':.6,'roughnessFactor':.35}})
 mesh=len(model['meshes']);model['meshes'].append({'name':'VisualMotor','primitives':[{'attributes':{'POSITION':pos,'NORMAL':norm},'indices':ind,'material':material}]})
 scene=model['scenes'][model.get('scene',0)]
 for i,(x,y) in enumerate([(2.15,0),(-2.15,0),(0,2.15),(0,-2.15)],1):
  node=len(model['nodes']);model['nodes'].append({'name':f'TemsiliMotor{i}','mesh':mesh,'translation':[x,y,-.25]});scene['nodes'].append(node)
