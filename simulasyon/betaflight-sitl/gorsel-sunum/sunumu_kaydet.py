from pathlib import Path
import json,time,subprocess,math,argparse,urllib.request
from playwright.sync_api import sync_playwright
from visual_motors import add_visual_motors
here=Path(__file__).resolve().parent
parser=argparse.ArgumentParser(description="Gorsel animasyon kaydi; fiziksel ucus testi degildir")
parser.add_argument("--url",default="http://127.0.0.1:8090")
parser.add_argument("--output",type=Path,default=here/"ciktilar")
args=parser.parse_args();out=args.output.resolve();out.mkdir(parents=True,exist_ok=True)
snapshot=json.loads((here/"gorunum-profili.json").read_text())
snapshot.update(armed=False,autopilot='manual',pos_enu=[0,0,0],rpy_deg=[0,0,35],motors=[0]*4,rpm=[0]*4)
mock="""(()=>{const Native=window.WebSocket;const sample=SAMPLE;
class VisualSocket {static OPEN=1;readyState=1;constructor(){this.timer=setInterval(()=>{let t=window.presentationStart?(performance.now()-window.presentationStart)/1000:0;let h=t<4?0:t<11?(t-4)/7*10.0:t<18?10.0:t<25?(25-t)/7*10.0:0;let d={...sample,pos_enu:[0,0,h+0.31],altitude_m:h};this.onmessage?.({data:JSON.stringify(d)});document.querySelector('#visual-height')?.replaceChildren(document.createTextNode('Görsel yükseklik: '+h.toFixed(2)+' m'));},33);setTimeout(()=>this.onopen?.({}),10)}send(){}close(){clearInterval(this.timer)}}
window.WebSocket=class extends Native {constructor(url,...args){if(String(url).endsWith(':5765'))return new VisualSocket();super(url,...args)}};})()
""".replace('SAMPLE',json.dumps(snapshot))
css=(here/'sunum.css').read_text()+'''
.avci-badges,.avci-actions,.avci-side-panel,.avci-hud,.avci-sticks-overlay {display:none!important}
.avci-arena-grid {grid-template-columns:1fr!important}
.avci-toolbar {display:none!important}
#visual-height {position:fixed;z-index:51;left:320px;top:145px;background:#0b1320dd;color:white;padding:14px;border-radius:8px;font:22px Arial}
'''
with sync_playwright() as p:
 b=p.chromium.launch(executable_path='/usr/bin/google-chrome',headless=False,args=['--window-size=1920,1080'])
 ctx=b.new_context(viewport={'width':1920,'height':1080},record_video_dir=str(out/'visual-raw'),record_video_size={'width':1920,'height':1080})
 origin=time.monotonic();page=ctx.new_page();page.set_default_timeout(25000)
 page.add_init_script("for(const[k,v]of Object.entries({firstRun:true,expertMode:true,showManualMode:true,analyticsOptOut:true,meteredConnection:true,darkTheme:0}))localStorage.setItem(k,JSON.stringify({[k]:v}));")
 page.add_init_script(mock)
 page.add_init_script("setInterval(()=>document.querySelectorAll('button').forEach(b=>{if(b.textContent.trim()==='OK'&&b.getClientRects().length)b.click()}),200)")
 model=json.loads(urllib.request.urlopen(args.url.rstrip('/')+'/resources/models/quad_x.gltf').read())
 add_visual_motors(model)
 scene=model['scenes'][model.get('scene',0)]
 root=len(model['nodes']);model['nodes'].append({'name':'PresentationNoseUp','children':scene['nodes'][:],'rotation':[-math.sqrt(.5),0,0,math.sqrt(.5)]});scene['nodes']=[root]
 page.route('**/resources/models/quad_x.gltf',lambda route:route.fulfill(json=model))
 errors=[];page.on('pageerror',lambda e:errors.append(str(e)))
 page.goto(args.url.rstrip('/')+'/?sunum=dikey',wait_until='domcontentloaded');page.wait_for_timeout(3500)
 def dismiss():page.evaluate("document.querySelectorAll('button').forEach(b=>{if(b.textContent.trim()==='OK')b.click()})")
 dismiss();page.locator('button[aria-label="Connect"][aria-haspopup="menu"]').click()
 page.get_by_role('menuitem',name='Betaflight SITL',exact=True).click()
 page.locator('.avci-sitl-root').wait_for();page.wait_for_timeout(3000);dismiss()
 page.add_style_tag(content=css)
 page.evaluate("""()=>{for(const [id,html]of Object.entries({'record-header':'<strong>MODELİN DİKEY HAREKET SUNUMU</strong><small>Betaflight yerel arayüzü • Kaynak STL modeli • Yeşil arazi ve koyu tema</small>','record-phase':'GÖRSEL ANİMASYON — Gerçek uçuş / SITL testi değildir. 4 temsili motor — 30° aşağı kamera. Fiziksel yerleşim doğrulanmadı.','visual-height':'Görsel yükseklik: 0.00 m'})){let d=document.createElement('div');d.id=id;d.innerHTML=html;document.body.appendChild(d)}window.dispatchEvent(new Event('resize'));}""")
 page.wait_for_timeout(2000);page.screenshot(path=str(out/'son-gorunum.png'))
 start=time.monotonic();lead=start-origin;page.evaluate('window.presentationStart=performance.now()')
 page.wait_for_timeout(13000);page.screenshot(path=str(out/'dikey-hareket-onizleme.png'));page.wait_for_timeout(15000)
 video=page.video;end=time.monotonic();page.close(run_before_unload=False);ctx.close();raw=str(video.path());b.close()
 (out/'gorsel-kayit.json').write_text(json.dumps({'lead':lead,'duration':end-start,'raw':raw,'page_errors':errors,'kind':'visual animation; not flight validation'},indent=2))
 target=out/'Model_Dikey_Hareket_Yesil_Arazi_Koyu_Tema.mp4'
 subprocess.run(['ffmpeg','-y','-ss',str(lead),'-i',raw,'-t','28','-an','-c:v','libx264','-preset','fast','-crf','21','-r','30','-pix_fmt','yuv420p','-movflags','+faststart',str(target)],check=True,stdout=subprocess.DEVNULL,stderr=open(out/'encode.log','w'))
 print(target,errors,flush=True)
