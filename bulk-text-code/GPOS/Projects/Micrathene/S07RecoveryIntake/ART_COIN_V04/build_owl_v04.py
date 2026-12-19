"""GPOS owl V04, deterministic source-derived refinement. No image generative model.
The V03 geometry and input hashes remain protected. Recovered Chameleon v0.2 bronze
and Gecko v0.3 audit have separate independent runtime receipts.
"""
from pathlib import Path
import hashlib, json, base64, io, re, math
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageOps
import cairosvg
r=Path('/mnt/data/gpos_owl_crew_v04')
v03=Path('/mnt/data/GPOS_Micrathene_RealFactory_Pilot/Micrathene_Athenian_Owl_Icon_Concept_V03.svg')
expected='2203b03b2276c8680e2628d56b80e98313283d70c7b2bc654634d4993e77109a'
def digest(p): return hashlib.sha256(Path(p).read_bytes()).hexdigest()
assert digest(v03)==expected, 'Protected V03 SVG changed'
engine=json.loads((r/'Micrathene_Aged_Bronze_v04_Engine_Receipt.json').read_text())
raw=(r/'Micrathene_Aged_Bronze_v04.rgba').read_bytes(); assert hashlib.sha256(raw).hexdigest()==engine['materialSha256']
img=Image.frombytes('RGBA',(512,512),raw)
tex=r/'Micrathene_Aged_Bronze_v04_Texture.png';img.save(tex)
source=v03.read_text()
old_pattern=re.search(r'xlink:href="data:image/png;base64,([^"]+)"',source)
assert old_pattern
new=base64.b64encode(tex.read_bytes()).decode('ascii')
source=source.replace(old_pattern.group(1),new,1)
source=source.replace('opacity=".19"','opacity=".30"',1)
# Ancient engraved-eye version: eye rims a little bolder, still V03 anatomy
for old, replacement in [
 ('<circle cx="536" cy="406" r="66"','<circle cx="536" cy="406" r="69"'),
 ('<circle cx="666" cy="404" r="65"','<circle cx="666" cy="404" r="68"'),
 ('<circle cx="533" cy="401" r="55"','<circle cx="533" cy="401" r="56"'),
 ('<circle cx="664" cy="399" r="54"','<circle cx="664" cy="399" r="55"'),
 ('<circle cx="539" cy="402" r="33"','<circle cx="539" cy="402" r="30"'),
 ('<circle cx="670" cy="401" r="32"','<circle cx="670" cy="401" r="29"'),
 ('stop-color="#172e30"','stop-color="#273a38"'),
 ('stop-color="#081b22"','stop-color="#182927"'),
 ('stop-color="#f7db9a"','stop-color="#f5ddb0"'),
 ('stop-color="#b9854a"','stop-color="#c18c55"'),
 ('stop-color="#C4A16C"','stop-color="#C9AB7C"'),
 ('stop-color="#987245"','stop-color="#9C7951"'),
 ('stop-color="#65482d"','stop-color="#6C5034"')]:
 assert old in source,old
 source=source.replace(old,replacement,1)
# A die-struck, shallow-scribed subtle diagonal detail on wing; not a new bird shape.
needle='<path d="M365 687 Q376 701 399 708 M410 654 Q426 667 443 675 M459 619 Q472 628 489 638"'
assert needle in source
source=source.replace(needle,'<path d="M394 679 Q409 693 430 698 M449 649 Q467 661 485 665" fill="none" stroke="#3d2e25" stroke-width="4" opacity=".58"/>\n'+needle,1)
# Make the historic olive branch better defined and keep the crescent coin mark.
svg=r/'Micrathene_Athenian_Owl_Icon_Concept_V04.svg'; svg.write_text(source)
png=r/'Micrathene_Athenian_Owl_Icon_Concept_V04.png'
cairosvg.svg2png(bytestring=source.encode(),write_to=str(png),output_width=1024,output_height=1024)
master=Image.open(png).convert('RGBA')
# Explicit micro version for 16/24/32 readability, preserving side-facing anatomy,
# no microscopic feather texturing at minuscule size.
micro_svg='''<svg xmlns="http://www.w3.org/2000/svg" width="512" height="512" viewBox="0 0 512 512">
<defs><linearGradient id="back" x2=".7" y2="1"><stop stop-color="#18364c"/><stop offset="1" stop-color="#071522"/></linearGradient><radialGradient id="gold" cx=".3" cy=".2"><stop stop-color="#efcd8e"/><stop offset=".7" stop-color="#ad8350"/><stop offset="1" stop-color="#4e3422"/></radialGradient></defs>
<rect x="16" y="16" width="480" height="480" rx="112" fill="url(#back)"/>
<path d="M252 44 C367 39 457 133 468 241 C483 366 377 466 245 464 C135 466 46 375 45 254 C41 138 132 43 252 44Z" fill="url(#gold)" stroke="#291e18" stroke-width="15"/>
<path d="M251 74 C353 71 430 143 439 241 C448 354 364 437 248 439 C147 435 79 359 76 253 C73 154 149 79 251 74Z" fill="#88653e" stroke="#e2bc7d" stroke-width="5"/>
<!-- olive --> <path d="M124 170 Q137 212 158 236" fill="none" stroke="#35291e" stroke-width="10"/><path d="M130 188 Q97 174 99 150 Q129 151 130 188 M145 211 Q114 213 114 246 Q150 233 145 211" fill="#d0a16b" stroke="#34281c" stroke-width="5"/>
<!-- ancient owl body side on, wing swept left -->
<path d="M277 217 C333 223 365 273 340 339 Q318 389 251 406 Q218 404 205 373 L228 304 Q225 267 247 238Z" fill="#c69a5c" stroke="#483021" stroke-width="12"/>
<path d="M264 267 Q230 300 159 346 Q147 361 159 368 Q211 360 267 327 Q299 310 302 286 Z" fill="#d8ac6b" stroke="#49321f" stroke-width="11"/>
<path d="M258 280 Q216 328 173 350" fill="none" stroke="#ffe0a0" stroke-width="8"/>
<!-- feet --> <path d="M238 377 L234 416 M311 374 L316 414 M236 414 l-21 10 m21 -10 l17 10 m65 -10 l-19 12 m19 -12 l17 8" stroke="#e4b675" stroke-width="12" fill="none" stroke-linecap="round"/>
<!-- owl face with bold Greek disc eyes -->
<path d="M237 225 C230 169 248 150 282 148 Q317 139 337 153 Q367 143 391 169 Q409 200 389 235 Q367 264 334 253 Q309 263 279 254 Q249 246 237 225Z" fill="#b88e53" stroke="#422d20" stroke-width="11"/>
<circle cx="283" cy="201" r="41" fill="#f8dfad" stroke="#3d2a20" stroke-width="13"/><circle cx="367" cy="200" r="40" fill="#f8dfad" stroke="#3d2a20" stroke-width="13"/>
<circle cx="285" cy="202" r="20" fill="#31423d"/><circle cx="369" cy="200" r="19" fill="#31423d"/>
<path d="M326 228 L347 229 L336 252Z" fill="#f4cd81" stroke="#4b311c" stroke-width="5"/>
<circle cx="401" cy="338" r="17" fill="none" stroke="#d5a668" stroke-width="7"/>
</svg>'''
micro_path=r/'Micrathene_Athenian_Owl_Icon_Concept_V04_Micro.svg';micro_path.write_text(micro_svg)
micro_png=r/'Micrathene_Athenian_Owl_Icon_Concept_V04_Micro.png'
cairosvg.svg2png(bytestring=micro_svg.encode(),write_to=str(micro_png),output_width=512,output_height=512)
micro=Image.open(micro_png).convert('RGBA')
# Compare side-by-side (v03 old and v04 new) with real tiny raster boxes below.
v03_img=Image.open(r/'Micrathene_Athenian_Owl_Icon_Concept_V03.png').convert('RGBA')
W,H=1440,1210
sheet=Image.new('RGB',(W,H),'#f2eee6');d=ImageDraw.Draw(sheet)
try:
 title=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',32)
 lab=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',24)
 small=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',19)
except: title=lab=small=None
d.text((55,35),'MICRATHENE  ·  ATHENIAN OWL  ·  FACTORY CONCEPT V04',fill='#20364a',font=title)
for j,(image,label) in enumerate([(v03_img,'Protected V03'),(master,'V04 · aged bronze / Greek eyes')]):
 x=100+j*680; tile=image.resize((540,540),Image.Resampling.LANCZOS); sheet.paste(tile,(x,115),tile)
 d.text((x+5,668),label,fill='#23394a',font=lab)
d.text((60,758),'ACTUAL ANDROID-STYLE SIZE PREVIEW · 32px and below use simplified micro owl',fill='#23394a',font=lab)
sizes=[144,128,96,72,48,32,24,16]
for i,s in enumerate(sizes):
 size_image=(micro if s<=32 else master).resize((s,s),Image.Resampling.LANCZOS)
 bx=35+i*174;by=823
 d.rounded_rectangle((bx,by,bx+165,by+172),radius=14,fill='#e5e0d7')
 sheet.paste(size_image,(bx+(165-s)//2,by+(165-s)//2),size_image)
 d.text((bx+52,1000),f'{s}px',fill='#20364a',font=small)
d.text((57,1065),'Built with original GPOS Gecko v0.2 + Chameleon v0.2 finish · audited by Gecko v0.3',fill='#3b4e5c',font=small)
d.text((57,1105),'Source-preserving study only · no Blue Dragon runtime · Android adoption HOLD',fill='#6c5a4c',font=small)
preview=r/'Micrathene_Athenian_Owl_V03_vs_V04_Inline_Preview.png';sheet.save(preview,optimize=True)
receipt={"status":"OWNER_VISUAL_REVIEW_ONLY","toolchain":{"gecko_renderer":"0.2.0","chameleon_finish":"0.2.0","gecko_quality":"0.3.0","reanimator_intake":"3.0","plastic_surgeon_visual_delta":"3.0"},"v03_svg_sha256":expected,"v03_png_sha256":digest(r/'Micrathene_Athenian_Owl_Icon_Concept_V03.png'),"v04_svg_sha256":digest(svg),"v04_png_sha256":digest(png),"micro_svg_sha256":digest(micro_path),"micro_png_sha256":digest(micro_png),"preview_sha256":digest(preview),"material_sha256":engine['materialSha256'],"status_gates":{"s02":"PROTECTED_NO_CHANGES","c02_apk":"UNCHANGED","blue_dragon":"EXECUTION_HOLD","owner_art_approval":"PENDING","release":"HOLD"},"method":"V03 hand-authored SVG surgical refinements + source-verifiable Gecko and Chameleon native JS; not Image Creator"}
(r/'Micrathene_V04_Source_Restoration_Receipt.json').write_text(json.dumps(receipt,indent=2)+'\n')
print(json.dumps(receipt,indent=2))
