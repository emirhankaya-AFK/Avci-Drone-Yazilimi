from pathlib import Path
from playwright.sync_api import sync_playwright
import json,hashlib,time
import argparse
parser=argparse.ArgumentParser(description='Yerel Betaflight model arayüzü kontrolü')
parser.add_argument('--url',default='http://127.0.0.1:8090')
parser.add_argument('--cikti',type=Path,default=Path('work/betaflight-kontrol'))
args=parser.parse_args()
base=Path(__file__).resolve().parent
out=args.cikti;out.mkdir(parents=True,exist_ok=True)
with sync_playwright() as p:
 b=p.chromium.launch(executable_path='/usr/bin/google-chrome',headless=True,args=['--enable-unsafe-swiftshader'])
 page=b.new_page(viewport={'width':1440,'height':1080},device_scale_factor=1)
 errors=[];page.on('pageerror',lambda e:errors.append(str(e)))
 page.add_locator_handler(page.get_by_role('button',name='OK',exact=True),lambda loc:loc.click())
 page.goto(args.url,wait_until='domcontentloaded',timeout=60000)
 page.wait_for_timeout(1500)
 if page.get_by_role('dialog').count()==0:
  page.get_by_role('button',name='Settings',exact=True).first.click();page.get_by_role('menuitem',name='Options',exact=True).click()
 dialog=page.get_by_role('dialog');expert=dialog.get_by_role('switch').first
 if expert.get_attribute('aria-checked')!='true':expert.click()
 virtual=page.get_by_text('Enable virtual connection mode',exact=True).locator('../..').get_by_role('switch')
 if virtual.get_attribute('aria-checked')!='true':virtual.click()
 page.get_by_role('combobox',name='Display units').click();page.get_by_role('option',name='Metric',exact=True).click()
 page.get_by_role('combobox').filter(has_text=__import__('re').compile('^(Auto|On|Off)$')).click();page.get_by_role('option',name='On',exact=True).click()
 page.screenshot(path=str(out/'01-sanal-baglanti-ayarlari.png'),full_page=True)
 dialog.get_by_role('button',name='Close',exact=True).click()
 page.locator('button[aria-label="Connect"][aria-haspopup="menu"]').click()
 page.get_by_role('menuitem',name='Virtual Mode (Experimental)',exact=True).click()
 dialog=page.get_by_role('dialog');dialog.get_by_role('combobox').click();page.get_by_role('option').filter(has_text='MSP: 1.48').click()
 page.screenshot(path=str(out/'02-sanal-profil.png'),full_page=True)
 dialog.get_by_role('button',name='Connect',exact=True).click()
 page.get_by_role('button',name='Setup',exact=True).wait_for(timeout=30000)
 page.locator('#canvas').wait_for();page.wait_for_timeout(1500)
 pose=[15,25,35]
 if page.get_by_role('button',name='OK',exact=True).count():page.get_by_role('button',name='OK',exact=True).click()
 page.get_by_role('button',name='Perspective',exact=True).click()
 page.wait_for_timeout(1000)
 assert '25.0' in page.locator('.attitude_info').inner_text(),page.locator('.attitude_info').inner_text()
 actual=page.request.get(args.url.rstrip('/')+'/resources/models/quad_x.gltf').body()
 expected=(base/'ders_modeli.gltf').read_bytes();assert actual==expected
 page.screenshot(path=str(out/'03-ders-modeli-setup.png'),full_page=True)
 page.get_by_role('button',name='Receiver',exact=True).click();page.wait_for_timeout(700)
 page.screenshot(path=str(out/'04-receiver-sanal.png'),full_page=True)
 page.get_by_role('button',name='Modes',exact=True).click();page.wait_for_timeout(700)
 page.screenshot(path=str(out/'05-modes-sanal.png'),full_page=True)
 page.get_by_role('button',name='Setup',exact=True).click();page.wait_for_timeout(700)
 page.get_by_role('button',name='Neutral',exact=True).click()
 page.wait_for_timeout(500)
 assert '0.0' in page.locator('.attitude_info').inner_text()
 result={'date':'2026-12-18','appVersion':'2026.12.2','upstreamCommit':'9ed9a74d7091c3e2293f3f89437ae9cf1c62e28a','mode':'Virtual Mode (Experimental)','mspApi':'1.48.0','modelSha256':hashlib.sha256(actual).hexdigest(),'syntheticPose':pose,'checks':['virtual_connection','custom_model_loaded','synthetic_angles_displayed','receiver_tab','modes_tab','neutral_pose'],'errors':errors,'browser':b.version,'hardwareConnected':False,'physicsValidated':False}
 (out/'dogrulama.json').write_text(json.dumps(result,ensure_ascii=False,indent=2));print(json.dumps(result,ensure_ascii=False),flush=True)
 assert not errors,errors
 b.close()
