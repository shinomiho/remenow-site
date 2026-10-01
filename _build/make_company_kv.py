# -*- coding: utf-8 -*-
"""株式会社リミー設立のお知らせ用KV画像を生成する。
実行: python3 _build/make_company_kv.py   （リポジトリ直下で）
サイトの配色（site.css の --navy / --accent）に合わせている。
"""
import os
from PIL import Image, ImageDraw, ImageFont

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, 'company-2026-kv.png')

W, H = 920, 518  # 16:9
NAVY = (45, 45, 107)
ACCENT = (123, 63, 120)
SOFT = (243, 238, 245)
INK = (31, 35, 64)
MUTED = (107, 107, 138)
WHITE = (255, 255, 255)

def serif(size):
    return ImageFont.truetype('/usr/share/fonts/opentype/noto/NotoSerifCJK-Bold.ttc', size, index=0)
def sans(size):
    return ImageFont.truetype('/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc', size, index=0)

im = Image.new('RGB', (W, H), WHITE)
d = ImageDraw.Draw(im)
d.rectangle([0, 0, W - 1, H - 1], outline=NAVY, width=5)
d.rectangle([5, H - 70, W - 6, H - 6], fill=SOFT)

logo = Image.open(os.path.join(ROOT, 'assets/logo_reme.png')).convert('RGBA')
lw = 190
logo = logo.resize((lw, round(logo.height * lw / logo.width)), Image.LANCZOS)
im.paste(logo, ((W - lw) // 2, 48), logo)

d.text((W / 2, 218), 'ANNOUNCEMENT', font=sans(20), fill=ACCENT, anchor='mm')
d.text((W / 2, 290), '株式会社リミーを設立しました', font=serif(52), fill=NAVY, anchor='mm')
d.line([(W / 2 - 60, 345), (W / 2 + 60, 345)], fill=ACCENT, width=3)
d.text((W / 2, 385), '2026年10月1日', font=sans(26), fill=INK, anchor='mm')
d.text((W / 2, H - 38), '採用しても、辞めない会社へ。', font=serif(24), fill=NAVY, anchor='mm')

im.save(OUT)
print('saved', OUT)
