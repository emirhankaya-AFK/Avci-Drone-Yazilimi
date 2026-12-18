from pathlib import Path
import json,subprocess,argparse
from docx import Document
from docx.shared import Inches,Pt,RGBColor
from docx.oxml import OxmlElement
from docx.oxml.ns import qn

parser=argparse.ArgumentParser()
parser.add_argument('--kayit-klasoru',type=Path,default=Path(__file__).resolve().parent/'ciktilar')
args=parser.parse_args();out=args.kayit_klasoru.resolve()
video=out/'Gorev_2_Gorsel_Animasyon.mp4'
meta=json.loads(subprocess.check_output(['ffprobe','-v','error','-show_entries','stream=codec_name,width,height,r_frame_rate','-show_entries','format=duration','-of','json',str(video)]))
record=json.loads((out/'gorev2-kayit.json').read_text())
stream=meta['streams'][0]
doc=Document();section=doc.sections[0]
section.page_width=Inches(8.5);section.page_height=Inches(11)
section.top_margin=section.bottom_margin=section.left_margin=section.right_margin=Inches(1)
for name,size in [('Normal',12),('Title',18),('Heading 1',15),('Caption',10)]:
 style=doc.styles[name];style.font.name='Times New Roman';style.font.size=Pt(size);style.font.color.rgb=RGBColor(0,0,0)
 style.paragraph_format.space_after=Pt(6)
 for key in ['ascii','hAnsi','eastAsia','cs']:style.element.get_or_add_rPr().get_or_add_rFonts().set(qn('w:'+key),'Times New Roman')
 for key in ['asciiTheme','hAnsiTheme','eastAsiaTheme','cstheme']:style.element.get_or_add_rPr().get_or_add_rFonts().attrib.pop(qn('w:'+key),None)
 for border in style.element.xpath('./w:pPr/w:pBdr/w:bottom'):border.set(qn('w:val'),'nil')
doc.styles['Normal'].paragraph_format.line_spacing=1.1
doc.add_heading('Görev 2 görsel sunum raporu',0)
doc.add_paragraph('Ders modelinin dik duruşu, yükselmesi, eğilmesi, yatay hareketi ve inişi yerel Betaflight arayüzündeki görsel sahnede gösterildi. Bu kayıt bir sunum animasyonudur. Gerçek veya sanal motorlara görev komutu göndermez ve aracın uçuş yeteneğini doğrulamaz.')
doc.add_heading('1. Kapsam ve kullanılan model',1)
doc.add_paragraph('Altı kaynak STL parçasının gövde geometrisi korundu. Model burnu yukarı bakacak şekilde pist halkasının üzerine yerleştirildi. Dört motor bölümü korundu; görünürlüğü artırmak için turuncu, temsili motor görselleri eklendi. Bu görsellerin konum ve ölçekleri üretim çizimiyle doğrulanmış değildir.')
doc.add_heading('2. Görünüm ve kamera',1)
doc.add_paragraph('Yeşil arazi ve koyu tema kullanıldı. Sahne kamerası 30° aşağı bakar ve yatay hareket boyunca modeli kadrajda tutar. Sunum görünümünde çevrim dışı kullanım bildiriminin görüntüyü örtmesi engellendi. Kamera, fiziksel FPV kamera testi anlamına gelmez.')
doc.add_heading('3. Görev 2 görsel senaryosu',1)
table=doc.add_table(rows=1,cols=2);table.style='Table Grid'
table.rows[0].cells[0].text='Görsel aşama';table.rows[0].cells[1].text='Sunumda gösterilen durum'
for a,b in [('Yükselme','Görsel yükseklik 10 m olur.'),('Eğilme','Gövde dik duruşa göre 70° eğilir.'),('Yatay hareket','Temsili motor göstergesi %100 yazarken mesafe göstergesi 500 m’ye ulaşır.'),('Duruş ve iniş','Gövde yeniden dik durur, aynı görsel konumda yükseklik sıfıra iner.')]:
 cells=table.add_row().cells;cells[0].text=a;cells[1].text=b
doc.add_paragraph('Bu sayılar kullanıcı tarafından istenen görsel senaryo değerleridir. Animasyonun süreleri gerçek hız, güç, itki veya görev süresi ölçümü değildir.')
doc.add_heading('4. Kayıt ve görsel kontrol',1)
doc.add_paragraph(f"MP4 kaydı {float(meta['format']['duration']):.0f} saniye, {stream['width']} × {stream['height']} piksel ve {stream['codec_name'].upper()} biçimindedir. Tarayıcıda kaydedilen sayfa hatası sayısı {len(record['page_errors'])} oldu. Video ve kaynak senaryo bu raporla birlikte saklandı.")
picture=out/'gorev2-yukselis.png'
doc.add_picture(str(picture),width=Inches(6.5))
doc.paragraphs[-1].paragraph_format.keep_with_next=True
doc.add_paragraph('Şekil 1. Yatay hareket sırasında 10 m, 70° ve temsili %100 göstergeleri. Görsel konum değerleri uçuş telemetrisi değildir.',style='Caption')
doc.add_heading('5. Simülasyon sonuçları',1)
doc.add_paragraph('Görsel senaryo oluşturuldu ve MP4 olarak kaydedildi. Bu sonuç, fizik tabanlı kararlı uçuş başarısı olarak yorumlanamaz. Önceki fizik denemesinde 2,5 m hover referansına rağmen bir örnekte 3,91 m yükseklik, 35,47 m/s yatay hız ve −136,72° roll görüldü; kararlı hover doğrulanamadı.')
doc.add_paragraph('Mevcut fizik motorunun standart Quad X varsayımı, ders modelinin mekanik düzeniyle eşleştirilmedi. Gerçek motor yerleşimi, itki yönleri, kütle ve atalet değerleri ile USB kumanda testi açık durumdadır. Önceki rapordaki genel başarılı uçuş ifadeleri bu görsel kayıtla doğrulanmış sayılmaz.')
doc.add_paragraph('Tekrar üretim kaydı: simulasyon/betaflight-sitl/gorsel-sunum/GOREV_2.md ve gorev2_sunumu_kaydet.py. Kaynak kod, görev komutu yerine yalnızca sunum pozları üretir.')
for table in doc.tables:
 borders=OxmlElement('w:tblBorders')
 for edge in ['top','left','bottom','right','insideH','insideV']:
  border=OxmlElement('w:'+edge);border.set(qn('w:val'),'single');border.set(qn('w:sz'),'4');border.set(qn('w:color'),'D9D9D9');borders.append(border)
 table._tbl.tblPr.append(borders)
 for cell in table.rows[0].cells:
  shade=OxmlElement('w:shd');shade.set(qn('w:fill'),'F2F2F2');cell._tc.get_or_add_tcPr().append(shade)
 header=OxmlElement('w:tblHeader');table.rows[0]._tr.get_or_add_trPr().append(header)
 for row in table.rows:
  for cell in row.cells:
   for p in cell.paragraphs:
    p.paragraph_format.space_after=Pt(4)
footer=section.footer.paragraphs[0];footer.alignment=1
field=OxmlElement('w:fldSimple');field.set(qn('w:instr'),'PAGE');footer._p.append(field)
target=out/'Gorev_2_Gorsel_Sunum_Raporu.docx';doc.save(target);print(target)
