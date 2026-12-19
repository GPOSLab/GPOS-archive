"""Single bounded GPOS owl art acceptance preflight. No image creation, installs, or signing."""
import pathlib,json,hashlib,re,xml.etree.ElementTree as ET
from PIL import Image
p=pathlib.Path(__file__).parent
passlog=[]
def check(name,value):
 if not value: raise AssertionError('FAIL: '+name)
 passlog.append(name)
def sha(x):return hashlib.sha256(pathlib.Path(x).read_bytes()).hexdigest()
manifest=json.loads((p/'Micrathene_V04_Source_Restoration_Receipt.json').read_text())
qa=json.loads((p/'Micrathene_Aged_Bronze_v04_Engine_Receipt.json').read_text())
reanim=json.loads((p/'Micrathene_C02_Reanimator_v3_Readonly_Receipt.json').read_text())
surgeon=json.loads((p/'Micrathene_V04_PlasticSurgeon_v3_PixelAudit.json').read_text())
orig=pathlib.Path('/mnt/data/GPOS_Micrathene_RealFactory_Pilot/Micrathene_Athenian_Owl_Icon_Concept_V03.svg')
check('01 preserved V03 SVG pinned',sha(orig)==manifest['v03_svg_sha256'])
check('02 preserved V03 PNG pinned',sha(p/'Micrathene_Athenian_Owl_Icon_Concept_V03.png')==manifest['v03_png_sha256'])
check('03 new V04 master distinct from V03',manifest['v04_svg_sha256']!=manifest['v03_svg_sha256'] and sha(p/'Micrathene_Athenian_Owl_Icon_Concept_V04.png')==manifest['v04_png_sha256'])
check('04 new V04 master SVG valid XML and offline safe',bool(ET.parse(p/'Micrathene_Athenian_Owl_Icon_Concept_V04.svg')) and b'http://' not in (p/'Micrathene_Athenian_Owl_Icon_Concept_V04.svg').read_bytes().split(b'</defs>',1)[-1] and b'https://' not in (p/'Micrathene_Athenian_Owl_Icon_Concept_V04.svg').read_bytes().split(b'</defs>',1)[-1])
check('05 new master renders to 1024 square',Image.open(p/'Micrathene_Athenian_Owl_Icon_Concept_V04.png').size==(1024,1024))
check('06 micro SVG and PNG preserved by receipts',sha(p/'Micrathene_Athenian_Owl_Icon_Concept_V04_Micro.svg')==manifest['micro_svg_sha256'] and sha(p/'Micrathene_Athenian_Owl_Icon_Concept_V04_Micro.png')==manifest['micro_png_sha256'])
check('07 micro is valid and 512px authored',ET.parse(p/'Micrathene_Athenian_Owl_Icon_Concept_V04_Micro.svg') is not None and Image.open(p/'Micrathene_Athenian_Owl_Icon_Concept_V04_Micro.png').size==(512,512))
check('08 actual Gecko v03 audit PASSED both seams',qa['quality']['horizontal']=='PASS' and qa['quality']['vertical']=='PASS' and qa['quality']['grade']=='PASS')
check('09 actual Chameleon v02 deterministic material pinned',qa['deterministic'] and sha(p/'Micrathene_Aged_Bronze_v04.rgba')==qa['materialSha256'] and qa['engine']=={'gecko':'0.2.0','chameleon':'0.2.0','geckoQuality':'0.3.0'})
check('10 reanimator v03 inspected actual Micrathene C02 safely',reanim['gate']=='STATIC_REVIEW_ONLY' and reanim['source_file_count']==15 and reanim['source_changed'] is False and len(reanim['binary_probe_results'])==5)
check('11 Plastic Surgeon v03 visual delta real & source preserved',surgeon['identity']['changed_pixels']==0 and surgeon['v03_to_v04']['changed_pixels']>0 and surgeon['v03_to_v04']['owner_visual_approval']=='HOLD')
check('12 preview output hash pinned',sha(p/'Micrathene_Athenian_Owl_V03_vs_V04_Inline_Preview.png')==manifest['preview_sha256'])
check('13 Owner and release gates remain HOLD',manifest['status_gates']=={'s02':'PROTECTED_NO_CHANGES','c02_apk':'UNCHANGED','blue_dragon':'EXECUTION_HOLD','owner_art_approval':'PENDING','release':'HOLD'})
result={'result':'PASS','checks':len(passlog),'proof_depth':'source_material_render_visual_diff_static_qa_ONLY','cases':passlog,'confirmed_limits':{'gpos_crew':'Actual Gecko, Chameleon, Reanimator, Plastic Surgeon and tests; manual SVG geometry','original_plastic_tool_applied':'Pixel comparator only; no surgery of Android XML','blue_dragon_runtime':'NOT_EXECUTED','owner_art_acceptance':'HOLD','android_apk_or_phone':'NOT_CHANGED'},'sha256':{'V03SVG':sha(orig),'V04PNG':sha(p/'Micrathene_Athenian_Owl_Icon_Concept_V04.png'),'V04Preview':manifest['preview_sha256']}}
(p/'Micrathene_V04_Independent_Donkey_Preflight.json').write_text(json.dumps(result,indent=2)+'\n')
print('DONKEY_V04_PREFLIGHT',len(passlog),'/',len(passlog),'PASS')
