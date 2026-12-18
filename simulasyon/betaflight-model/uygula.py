"""Ders modelini yerel Betaflight kaynak kopyasının görsel varlığına uygular."""
from pathlib import Path
import argparse,json,shutil,hashlib,subprocess
from model_hazirla import convert

if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('betaflight_klasoru',type=Path)
    args=parser.parse_args();app=args.betaflight_klasoru.resolve()
    target=app/'resources/models/quad_x.gltf'
    if not target.is_file():parser.error('Betaflight resources/models/quad_x.gltf bulunamadı')
    base=Path(__file__).resolve().parent
    generated=base/'ders_modeli.gltf'
    info=convert(base.parent/'model-inceleme/modeller',generated)
    backup=target.with_suffix('.gltf.ders-oncesi')
    if not backup.exists():shutil.copy2(target,backup)
    shutil.copy2(generated,target)
    patch=base/'betaflight-ders-modeli.patch'
    check=subprocess.run(['git','-C',str(app),'apply','--check',str(patch)],capture_output=True)
    if check.returncode==0:
        subprocess.run(['git','-C',str(app),'apply',str(patch)],check=True)
    else:
        reverse=subprocess.run(['git','-C',str(app),'apply','--reverse','--check',str(patch)],capture_output=True)
        if reverse.returncode:
            raise RuntimeError('Yama bu kaynak sürümüne uygulanamadı. 2026.12.2 kaynak kopyasını kullanın.')
    info['upstreamCommit']=subprocess.check_output(['git','-C',str(app),'rev-parse','HEAD'],text=True).strip()
    info['generatedSha256']=hashlib.sha256(generated.read_bytes()).hexdigest()
    (base/'model-kaydi.json').write_text(json.dumps(info,ensure_ascii=False,indent=2))
    print('Betaflight önizleme modeli güncellendi. Fiziksel araç yapılandırması değişmedi.')
