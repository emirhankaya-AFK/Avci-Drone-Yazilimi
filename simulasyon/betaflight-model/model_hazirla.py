"""STL parçalarını Betaflight önizlemesi için glTF 2.0 dosyasına dönüştürür."""
from pathlib import Path
import argparse,base64,hashlib,json,math,struct

def convert(source: Path, target: Path):
    files=sorted(source.glob('*.stl'))
    if len(files)!=6:
        raise ValueError('Altı kaynak STL parçası gerekiyor')
    records=[];all_points=[]
    for path in files:
        raw=path.read_bytes()
        count=struct.unpack_from('<I',raw,80)[0]
        if len(raw)!=84+50*count:
            raise ValueError(f'Geçersiz ikili STL {path.name}')
        faces=[]
        for i in range(count):
            values=struct.unpack_from('<12fH',raw,84+i*50)
            vertices=[tuple(values[j:j+3]) for j in [3,6,9]]
            faces.append((tuple(values[:3]),vertices));all_points.extend(vertices)
        records.append((path,raw,faces))
    lower=[min(p[i] for p in all_points) for i in range(3)]
    upper=[max(p[i] for p in all_points) for i in range(3)]
    center=[(a+b)/2 for a,b in zip(lower,upper)]
    scale=7/max(b-a for a,b in zip(lower,upper))
    colors={'NoseCone':[.18,.8,.67,1],'FrontBody':[.6,.72,.8,1],
            'MidBody':[.25,.55,.72,1],'Hatch':[1,.65,.16,1],
            'CarbonFrame':[.12,.15,.2,1],'TailCone':[.5,.75,.76,1]}
    gltf={'asset':{'version':'2.0','generator':'STL model preview converter'},
          'scene':0,'scenes':[{'nodes':[]}],'nodes':[],'meshes':[],
          'materials':[],'accessors':[],'bufferViews':[],'buffers':[]}
    data=bytearray()
    def accessor(values,kind,component):
        while len(data)%4:data.append(0)
        start=len(data);flat=[x for row in values for x in row] if kind=='VEC3' else values
        data.extend(struct.pack('<'+('f' if component==5126 else 'I')*len(flat),*flat))
        view=len(gltf['bufferViews']);gltf['bufferViews'].append({'buffer':0,'byteOffset':start,'byteLength':len(data)-start})
        obj={'bufferView':view,'componentType':component,'count':len(values),'type':kind}
        if kind=='VEC3':obj.update(min=[min(v[j] for v in values) for j in range(3)],max=[max(v[j] for v in values) for j in range(3)])
        gltf['accessors'].append(obj);return len(gltf['accessors'])-1
    for i,(path,raw,faces) in enumerate(records):
        vertices=[];normals=[];indices=[];lookup={}
        for normal,points in faces:
            nx,ny,nz=normal;n=(ny,-nz,-nx);length=math.sqrt(sum(x*x for x in n));n=tuple(x/length for x in n) if length else (0,1,0)
            for point in points:
                px,py,pz=[(point[j]-center[j])*scale for j in range(3)]
                v=(py,-pz,-px);key=v+n
                if key not in lookup:
                    lookup[key]=len(vertices);vertices.append(v);normals.append(n)
                indices.append(lookup[key])
        pa=accessor(vertices,'VEC3',5126);na=accessor(normals,'VEC3',5126);ia=accessor(indices,'SCALAR',5125)
        gltf['materials'].append({'name':path.stem,'doubleSided':True,'pbrMetallicRoughness':{'baseColorFactor':colors[path.stem],'metallicFactor':0,'roughnessFactor':.7}})
        gltf['meshes'].append({'name':path.stem,'primitives':[{'attributes':{'POSITION':pa,'NORMAL':na},'indices':ia,'material':i}]})
        gltf['nodes'].append({'name':path.stem,'mesh':i});gltf['scenes'][0]['nodes'].append(i)
    gltf['buffers']=[{'byteLength':len(data),'uri':'data:application/octet-stream;base64,'+base64.b64encode(data).decode()}]
    gltf['extras']={'purpose':'Visual preview only','sourceUnits':'unspecified','displayScale':scale,'sourceCenter':center,'displayAxes':['source Y','negative source Z','negative source X'],'sourceSha256':{p.name:hashlib.sha256(raw).hexdigest() for p,raw,_ in records},'triangleCount':sum(len(f) for _,_,f in records)}
    target.parent.mkdir(parents=True,exist_ok=True)
    target.write_text(json.dumps(gltf,separators=(',',':')),encoding='utf-8')
    return gltf['extras']

if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--kaynak',type=Path,default=Path(__file__).resolve().parents[1]/'model-inceleme/modeller')
    parser.add_argument('--cikti',type=Path,default=Path(__file__).resolve().parent/'ders_modeli.gltf')
    args=parser.parse_args();print(json.dumps(convert(args.kaynak,args.cikti),ensure_ascii=False,indent=2))
