#!/usr/bin/env python3
"""WünderKinder Art School 024: PENCIL-ONLY wing/fuselage construction.

Recovered original WK geometry modules are used read-only. This lesson has
TWO INDEPENDENT hand-authored main-wing Bézier paths (not opposite()/mirror).
No generative AI tools, no HTTP, no photo compositing into artwork, no ink/colour.
Pillow arranges already-produced pencil drawings into a classroom sheet only.
"""
from __future__ import annotations
import argparse, hashlib, io, json, ast
from pathlib import Path
from xml.etree import ElementTree as ET
from PIL import Image,ImageDraw,ImageOps
import numpy as np
import WunderKinder_Lessons_011_to_014_Glider_Evolution as geo
import WunderKinder_Lesson_009_ArtSchool_Butterfly as wk9

ROOT=Path(__file__).resolve().parent
W,H=640,440
PAPER=(250,250,250)
PENCILS={
  'paper':PAPER,
  'gesture':(205,205,205),
  'construction':(183,183,183),
  'pencil':(115,115,115),
  'contour':(83,83,83),
  'guide':(221,221,221),
}
FILES=['WK024_01_Gesture_Only.png','WK024_02_Fuselage_Pencil.png',
       'WK024_03_Two_Independently_Drawn_Wings.png','WK024_04_Pencil_Assembly.png']

def digest(p):return hashlib.sha256(Path(p).read_bytes()).hexdigest()
def curve(*segs):return wk9.connect_beziers(segs)

# NEW independently-authored silhouettes, observed against the owner's actual
# photo: two similar but perspective-different broad swept foam panels.
# Not imported from ref.TOP / ref.BOTTOM, and no geometric mirror operation.
UPPER_WING=curve(
  ((275,228),(261,203),(236,147),(218,106)),
  ((218,106),(212,91),(213,78),(220,74)),
  ((220,74),(230,65),(250,72),(259,85)),
  ((259,85),(285,120),(324,192),(348,237)),
  ((348,237),(327,244),(291,240),(275,228)),
)
LOWER_WING=curve(
  ((283,243),(298,279),(341,350),(370,377)),
  ((370,377),(389,398),(404,403),(416,395)),
  ((416,395),(432,383),(406,347),(390,313)),
  ((390,313),(377,283),(362,259),(348,232)),
  ((348,232),(319,230),(293,233),(283,243)),
)
FUSELAGE=curve(
  ((86,279),(126,267),(206,250),(298,232)),
  ((298,232),(398,213),(484,196),(555,187)),
  ((555,187),(562,186),(567,190),(565,194)),
  ((565,194),(532,205),(401,233),(307,254)),
  ((307,254),(210,276),(133,291),(94,289)),
  ((94,289),(86,287),(83,284),(86,279)),
)
CANOPY=curve(
  ((126,268),(138,260),(169,254),(199,250)),
  ((199,250),(211,249),(218,249),(222,252)),
  ((222,252),(222,256),(209,258),(197,261)),
  ((197,261),(166,267),(140,274),(127,277)),
  ((127,277),(123,275),(122,272),(126,268)),
)

# Standalone gesture-level structure (not a drawn finished plane).
BODY_AXIS=curve(((92,282),(235,262),(406,219),(561,191)))
WING_AXIS=curve(((236,83),(276,178),(348,294),(405,391)))

def style():
    geo.C.update(PENCILS)
    wk9.C.update(geo.C)

def scene(stage:int):
    if stage not in (1,2,3,4):raise ValueError('stage must be 1..4')
    style()
    c=geo.QuickCanvas(W,H)
    p=geo.Pen(c)
    b=geo.Brush(p,'wk024-step'+str(stage))
    if stage==1:
        b.stroke(BODY_AXIS,'gesture',2.2,'gesture-body-axis')
        b.stroke(WING_AXIS,'construction',1.7,'gesture-wing-axis')
        b.circle(311,241,3.1,'construction','gesture-wing-box')
        b.stroke([(94,270),(94,295)],'guide',.9,'body-front-proportion')
        b.stroke([(558,180),(558,206)],'guide',.9,'body-rear-proportion')
    elif stage==2:
        b.stroke(BODY_AXIS,'guide',.9,'body-axis-guide')
        b.stroke(FUSELAGE+[FUSELAGE[0]],'pencil',1.7,'fuselage-pencil-contour')
        b.stroke(CANOPY+[CANOPY[0]],'construction',1.2,'short-canopy-guide')
        b.stroke(WING_AXIS,'guide',.9,'where-wings-will-attach')
    elif stage==3:
        b.stroke(UPPER_WING+[UPPER_WING[0]],'pencil',1.9,'independent-upper-wing')
        b.stroke(LOWER_WING+[LOWER_WING[0]],'pencil',1.9,'independent-lower-wing')
        # Root box guide: a reference point, NOT a flip or reflection axis.
        b.circle(316,241,3.1,'construction','wing-root-locator')
        b.stroke([(305,241),(329,241)],'construction',.9,'wing-root-reference')
    else:
        b.stroke(UPPER_WING+[UPPER_WING[0]],'pencil',1.6,'upper-wing-contour')
        b.stroke(LOWER_WING+[LOWER_WING[0]],'pencil',1.6,'lower-wing-contour')
        # White paper mask of fuselage gives honest wing/body occlusion without
        # introducing colour. It is not a clipped or generated photo composite.
        b.poly(FUSELAGE,'paper','fuselage-paper-mask')
        b.stroke(FUSELAGE+[FUSELAGE[0]],'contour',1.9,'fuselage-final-pencil')
        b.stroke(CANOPY+[CANOPY[0]],'pencil',1.4,'canopy-placement')
        b.stroke(BODY_AXIS,'guide',.75,'construction-axis')
    svg=(f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">'
        f'<title>WünderKinder Art School 024 pencil stage {stage}</title>'
        '<desc>Original procedural pencil geometry, no model generation, no bitmap embedding.</desc>'
        '<rect width="640" height="440" fill="#fafafa"/>'
        '<g id="wk024-own-pencil-geometry">'+''.join(p.svg)+'</g></svg>').encode()
    return c.png(PAPER),svg

def main(out:Path):
    baseline_photo_hash=digest(ROOT/'20261102_232758.jpg')
    baseline_parent_hashes={name:digest(ROOT/name) for name in ['WunderKinder_Lessons_011_to_014_Glider_Evolution.py', 'WunderKinder_Lesson_009_ArtSchool_Butterfly.py','WunderKinder_Lesson_023_Glider_By_Parts.py']}
    out.mkdir(parents=True,exist_ok=False)
    results={}
    for k,fn in enumerate(FILES,1):
        png,svg=scene(k)
        (out/fn).write_bytes(png)
        (out/fn.replace('.png','.svg')).write_bytes(svg)
        results[k]=(png,svg)
    sheet=Image.new('RGB',(1320,955),PAPER)
    d=ImageDraw.Draw(sheet)
    titles=['01  GESTURE: structure only','02  PENCIL: body + canopy outline',
            '03  PENCIL: each wing drawn independently','04  PENCIL: attach and check']
    for k,fn in enumerate(FILES,1):
        i=k-1;ox=14+(i%2)*653;oy=14+(i//2)*471
        d.text((ox+6,oy),titles[i],fill=(73,73,73))
        im=Image.open(out/fn).convert('RGB')
        sheet.paste(im,(ox,oy+23))
        d.rectangle((ox,oy+23,ox+639,oy+462),outline=(204,204,204),width=1)
    sheet.save(out/'WK024_Pencil_First_Contact_Sheet.png',optimize=True)
    # Tests explicitly distinguish structure from visual approval.
    checks={
      'four_pencil_stages':len(results)==4,
      'monochrome_art_and_sheet':all(np.array_equal(a[:,:,0],a[:,:,1]) and np.array_equal(a[:,:,1],a[:,:,2]) for a in [np.asarray(Image.open(out/n).convert('RGB')) for n in FILES+['WK024_Pencil_First_Contact_Sheet.png']]),
      'independent_curves_not_flipped':UPPER_WING!=LOWER_WING and all(not (isinstance(n,ast.Call) and ((isinstance(n.func,ast.Name) and n.func.id in ('opposite','mirror')) or (isinstance(n.func,ast.Attribute) and n.func.attr in ('opposite','mirror')))) for n in ast.walk(ast.parse(Path(__file__).read_text()))),
      'no_ink_colour_sky':all('sky' not in svg.decode().lower() and 'cloud' not in svg.decode().lower() for _,svg in results.values()),
      'no_tail_until_separate_lesson':all('tail' not in svg.decode().lower() for _,svg in results.values()),
      'stage01_no_canopy_or_panel_contours':'canopy' not in results[1][1].decode() and 'wing-contour' not in results[1][1].decode(),
      'stage02_only_body_and_canopy':'fuselage-pencil-contour' in results[2][1].decode() and 'independent-upper-wing' not in results[2][1].decode(),
      'stage03_both_separate_wings':all(t in results[3][1].decode() for t in ('independent-upper-wing','independent-lower-wing')),
      'stage04_joins_both_wings_to_body':all(t in results[4][1].decode() for t in ('upper-wing-contour','lower-wing-contour','fuselage-paper-mask','fuselage-final-pencil')),
      'no_external_embedded_bitmaps':all(not any(e.tag.endswith('image') for e in ET.fromstring(s).iter()) for _,s in results.values()),
      'reproduction_exact':all(scene(k)==results[k] for k in results),
      'original_reference_photo_unchanged':digest(ROOT/'20261102_232758.jpg')==baseline_photo_hash,
      'parent_sources_unchanged':all(digest(ROOT/n)==v for n,v in baseline_parent_hashes.items()),
    }
    upstream=['WunderKinder_Lessons_011_to_014_Glider_Evolution.py','WunderKinder_Lesson_009_ArtSchool_Butterfly.py',
              'WunderKinder_Lesson_023_Glider_By_Parts.py','20261102_232758.jpg']
    receipt={'project':'GPOS / WünderKinder / Art School', 'lesson':24,
       'description':'Pencil-first two independently authored wing halves and fuselage construction',
       'execution':'actual original local Python renderer; no image-generation model invoked',
       'scope':'local pencil drawing exercise, not visually approved complete aircraft',
       'source_sha256':digest(__file__),
       'parents_sha256':{n:digest(ROOT/n) for n in upstream},
       'checks':checks,'passed':sum(checks.values()),'total':len(checks),
       'outputs_sha256':{f.name:digest(f) for f in sorted(out.iterdir()) if f.suffix in ('.png','.svg')},
       'next':'Art Fairy visually inspect; if accepted, separate tail pencil lesson; no color until components approved'}
    (out/'WK024_Receipt.json').write_text(json.dumps(receipt,indent=2,ensure_ascii=False)+'\n')
    if not all(checks.values()):raise RuntimeError({k:v for k,v in checks.items() if not v})
    print(f"WK024: {receipt['passed']}/{receipt['total']} local checks PASS; {out}")

if __name__=='__main__':
    ap=argparse.ArgumentParser();ap.add_argument('--out',type=Path,required=True)
    args=ap.parse_args();main(args.out)
