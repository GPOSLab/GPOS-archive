#!/usr/bin/env python3
"""WünderKinder / Lesson 003 — The Crayon Box.

Purely procedural, seed-reproducible variation of our OWN geometric strokes.
Reuses the Lesson 002 wordmark renderer (itself built on Lesson 001).
No image-generation model, downloaded font or third-party image creator.
Pillow is used ONLY to mount existing self-rendered transparent PNGs on a
presentation/contact sheet; it does not draw the five wordmarks or faces.

Usage:
    python WunderKinder_Lesson_003.py --seed 20261103
    python WunderKinder_Lesson_003.py --seed 71 --output-dir /tmp/wk-lesson003

The original lessons and the earlier approved-looking logo are read-only.
"""
from __future__ import annotations

import argparse
from dataclasses import dataclass, asdict
from io import BytesIO
import hashlib
import json
from pathlib import Path
import random

from PIL import Image, ImageDraw, ImageFont
import WunderKinder_Lesson_002 as wk2

HOME = Path(__file__).resolve().parent
CRAYONS = {
    "Grape": ((91, 70, 153), (241, 148, 158)),
    "Ocean": ((48, 112, 156), (80, 180, 188)),
    "Berry": ((155, 72, 122), (230, 151, 92)),
    "Meadow": ((52, 123, 102), (236, 168, 103)),
    "Sunbeam": ((169, 101, 55), (228, 128, 150)),
}
PAPER = (252, 247, 241)
CARD_TINTS = {
    "Grape": (245, 240, 254),
    "Ocean": (237, 248, 252),
    "Berry": (254, 241, 247),
    "Meadow": (240, 250, 241),
    "Sunbeam": (255, 248, 234),
}
# Names chosen to protect: only new Lesson 003 files can be written.
PROTECTED = (
    "WunderKinder_Lesson_001.py",
    "WunderKinder_Lesson_001_Receipt.json",
    "WunderKinder_First_Smiley.png",
    "WunderKinder_First_Smiley.svg",
    "WunderKinder_First_Smiley_Preview.png",
    "WunderKinder_Lesson_002.py",
    "WunderKinder_Lesson_002_Receipt.json",
    "WunderKinder_Lesson_002_Preview.png",
    "WunderKinder_Lesson_002_Wordmark.png",
    "WunderKinder_Lesson_002_Wordmark.svg",
    "WunderKinder_Lesson_002_Handoff.md",
    "WunderKinder_Logo_Concept.png",
    "WunderKinder_Logo_Concept.svg",
    "WunderKinder_App_Icon_Concept.png",
    "WunderKinder_App_Icon_Concept.svg",
)


def digest(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def protected_hashes() -> dict[str,str]:
    return {name:digest((HOME/name).read_bytes()) for name in PROTECTED}


@dataclass(frozen=True)
class Choice:
    number: int
    crayon: str
    scale: float
    gap: float


def choose(seed: int) -> list[Choice]:
    """Exact deterministic sequence, independent of Python randomized hashing."""
    seed_integer = int.from_bytes(hashlib.sha256(f"WünderKinder/003/{seed}".encode()).digest()[:16], "big")
    rng = random.Random(seed_integer)
    names = list(CRAYONS)
    rng.shuffle(names)
    return [Choice(number=i+1,crayon=name,
                   scale=round(rng.uniform(0.90,1.065),3),
                   gap=round(rng.uniform(26,62),1))
            for i,name in enumerate(names)]


def render(choice: Choice) -> tuple[bytes,bytes,dict]:
    # Runtime palette extension: existing Lesson 002 SOURCE FILE is unchanged.
    key = "lesson003-"+choice.crayon
    wk2.PALETTES[key] = CRAYONS[choice.crayon]
    canvas,svg,meta = wk2.compose(scale=choice.scale, gap=choice.gap, palette=key)
    return canvas.png(),svg,meta


def font(size: int, bold: bool=False):
    # For GALLERY CAPTIONS only. The drawing engine never uses a font.
    path = ("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf" if bold else
            "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf")
    try: return ImageFont.truetype(path,size)
    except OSError: return ImageFont.load_default()


def montage(selections: list[tuple[Choice,bytes]]) -> bytes:
    """Matte and labels for viewing; actual artwork comes exclusively from render()."""
    w,h = 1980,1190
    image = Image.new('RGB',(w,h),PAPER)
    d = ImageDraw.Draw(image)
    d.text((80,36),'THE CRAYON BOX',font=font(50,True),fill=(78,68,92))
    d.text((83,101),'WünderKinder · Drawing Lesson 003 · five choices from one seed',
           font=font(23),fill=(118,104,120))
    slots=[(56,165),(1004,165),(56,490),(1004,490),(530,815)]
    for (choice,png),(x,y) in zip(selections,slots):
        card_w,card_h=920,302
        tint=CARD_TINTS[choice.crayon]
        d.rounded_rectangle((x,y,x+card_w,y+card_h),radius=27,fill=tint,outline=(225,217,225),width=2)
        ink=CRAYONS[choice.crayon][0]
        d.ellipse((x+28,y+25,x+66,y+63),fill=ink)
        d.text((x+79,y+27),f'{choice.number:02d}  {choice.crayon}',font=font(25,True),fill=(79,72,88))
        # Resize and paste only; no external renderer used for the artistic mark.
        art=Image.open(BytesIO(png)).convert('RGBA')
        target_w=886
        resized=art.resize((target_w,round(art.height*target_w/art.width)),Image.Resampling.LANCZOS)
        # White-space intrinsic to the 1500x430 engine canvas is preserved.
        image.paste(resized,(x+17,y+63),resized)
        d.text((x+31,y+270),f'size {choice.scale:.3f}   ·   space {choice.gap:.1f}',
               font=font(17),fill=(133,123,136))
    d.text((80,1154),'Original geometry · repeatable choices · no pretrained model',
           font=font(17),fill=(128,114,128))
    buf=BytesIO();image.save(buf,format='PNG',optimize=True)
    return buf.getvalue()


def run(seed:int,output_dir:Path,write:bool=True):
    before=protected_hashes()
    plan=choose(seed)
    renders=[(c,*render(c)) for c in plan]
    # Verify both image AND vector output: not just seed/parameter equality.
    rerenders=[(c,*render(c)) for c in choose(seed)]
    hashes1=[(digest(png),digest(svg)) for _,png,svg,_ in renders]
    hashes2=[(digest(png),digest(svg)) for _,png,svg,_ in rerenders]
    newplan=choose(seed+1)
    outputs={}
    for c,png,svg,_ in renders:
        for ext,payload in (("png",png),("svg",svg)):
            name=f"WunderKinder_Lesson_003_Variation_{c.number:02d}.{ext}"
            outputs[name]=payload
    sheet=montage([(c,png) for c,png,svg,meta in renders])
    outputs['WunderKinder_Lesson_003_Crayon_Box.png']=sheet
    after=protected_hashes()

    # Real rendered-pixel boundary and transparency inspection via Pillow.
    content_checks=[]
    for c,png,svg,meta in renders:
        im=Image.open(BytesIO(png)).convert('RGBA')
        alpha=im.getchannel('A')
        bbox=alpha.getbbox()
        content_checks.append({
            'valid_rgba':im.mode=='RGBA' and im.size==(1500,430),
            'visible_ink':bbox is not None,
            'ink_inside_canvas':bbox is not None and bbox[0]>=20 and bbox[1]>=20 and bbox[2]<=1480 and bbox[3]<=410,
            'native_svg':b'<text' not in svg and b'<polyline' in svg and b'<circle' in svg,
            'face_centered':abs(meta['name_face_center_delta_px'])<8,
            'round_dot_eyes':len(meta['eyes'])==2 and meta['eyes'][0][1]==meta['eyes'][1][1],
            'positive_gap':meta['face_left_x'] > meta['word_right_x'],
        })
    tests={
        'five_distinct_crayon_choices':len(set(c.crayon for c in plan))==5,
        'five_distinct_visual_files':len({x[0] for x in hashes1})==5,
        'same_seed_reproducible_png_and_svg':hashes1==hashes2,
        'different_seed_changes_plan':plan!=newplan,
        'choice_size_and_spacing_vary':len(set(c.scale for c in plan))>1 and len(set(c.gap for c in plan))>1,
        'all_rendered_images_valid':all(c['valid_rgba'] for c in content_checks),
        'all_rendered_art_visible':all(c['visible_ink'] for c in content_checks),
        'all_art_unclipped':all(c['ink_inside_canvas'] for c in content_checks),
        'all_svg_self_drawn':all(c['native_svg'] for c in content_checks),
        'all_faces_vertically_centred':all(c['face_centered'] for c in content_checks),
        'all_two_round_eyes':all(c['round_dot_eyes'] for c in content_checks),
        'all_gaps_positive':all(c['positive_gap'] for c in content_checks),
        'earlier_sources_and_art_unchanged':before==after,
        'contact_sheet_png_valid':Image.open(BytesIO(sheet)).size==(1980,1190),
    }
    assert all(tests.values()), tests
    receipt={
        'project':'WünderKinder',
        'lesson':'003 — The Crayon Box: palette, seeded selection, size and spacing',
        'qualification':'LOCAL SOURCE-ONLY PASS; Grandpa/Grandma native device and product QA NOT RUN',
        'seed':seed,
        'choices':[asdict(c) for c in plan],
        'procedural_not_learned_ai':True,
        'external_image_creator':False,
        'fonts_used_in_wordmark':False,
        'montage_tool':'Pillow (layout of self-rendered PNGs and separate caption text only)',
        'test_results':tests,
        'checks_passed':sum(tests.values()),
        'checks_total':len(tests),
        'per_image_pixel_checks':content_checks,
        'output_sha256':{k:digest(v) for k,v in outputs.items()},
        'protected_sha256':before,
        'source_lesson_001_sha256':before['WunderKinder_Lesson_001.py'],
        'source_lesson_002_sha256':before['WunderKinder_Lesson_002.py'],
        'lesson_003_source_sha256':digest(Path(__file__).read_bytes()),
        'gate':'Owner HOLD: no rename lock, app integration, installations or release',
        'next_lesson_proposal':'004 — learn a new shape (a flower or a simple butterfly), controlling arrangement with seeded colours',
    }
    if write:
        output_dir.mkdir(parents=True,exist_ok=True)
        for filename,payload in outputs.items():
            (output_dir/filename).write_bytes(payload)
        receiptname='WunderKinder_Lesson_003_Receipt.json'
        (output_dir/receiptname).write_text(json.dumps(receipt,indent=2,ensure_ascii=False)+'\n',encoding='utf-8')
    return receipt


def main():
    ap=argparse.ArgumentParser()
    ap.add_argument('--seed',type=int,default=20261103)
    ap.add_argument('--output-dir',type=Path,default=HOME)
    a=ap.parse_args()
    result=run(a.seed,a.output_dir)
    print(json.dumps({'seed':result['seed'],'choices':result['choices'],
                      'checks':f"{result['checks_passed']}/{result['checks_total']}",
                      'contact_sheet_sha256':result['output_sha256']['WunderKinder_Lesson_003_Crayon_Box.png']},
                     indent=2,ensure_ascii=False))

if __name__=='__main__':main()
