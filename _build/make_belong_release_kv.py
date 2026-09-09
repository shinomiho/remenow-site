# -*- coding: utf-8 -*-
"""be-long 発売開始のKV画像を生成する。
実行: python3 _build/make_belong_release_kv.py   （リポジトリ直下で）
既存の belong-seminar-2026-kv.png と同じ配色・レイアウトに合わせている。
"""
import os
from PIL import Image, ImageDraw, ImageFont

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, 'belong-release-2026-kv.png')

W, H = 920, 518  # 16:9（news.html のカードは aspect-ratio:16/9 で切り抜くため）
NAVY = (13, 78, 132)
PURPLE = (84, 65, 143)
RED = (224, 0, 0)
BLACK = (0, 0, 0)
WHITE = (255, 255, 255)

FONT_DIR = '/System/Library/Fonts'
def f(weight, size):
    return ImageFont.truetype(os.path.join(FONT_DIR, f'ヒラギノ角ゴシック W{weight}.ttc'), size)

im = Image.new('RGB', (W, H), WHITE)
d = ImageDraw.Draw(im)
d.rectangle([0, 0, W - 1, H - 1], outline=NAVY, width=5)

# ── 見出し（左上）
def runs(x, y, parts, font):
    for text, color in parts:
        d.text((x, y), text, font=font, fill=color)
        x += d.textlength(text, font=font)

h1 = f(7, 46)
runs(38, 44, [('人的資本は、', BLACK)], h1)
runs(38, 114, [('開示', PURPLE), ('の前に', BLACK), ('計測', RED), ('を。', BLACK)], h1)

# ── ロゴ（右上：alterna／その下：be-long）
alterna = Image.open(os.path.join(ROOT, 'assets/logo_alterna.png')).convert('RGB')
aw = 132
alterna = alterna.resize((aw, round(alterna.height * aw / alterna.width)), Image.LANCZOS)
im.paste(alterna, (W - 38 - aw, 38))

belong = Image.open(os.path.join(ROOT, 'assets/logo_belong.png')).convert('RGBA')
bw = 292
belong = belong.resize((bw, round(belong.height * bw / belong.width)), Image.LANCZOS)
im.paste(belong, (W - 60 - bw, 96), belong)

# ── 帯
def band(y0, y1, text, font, pad=34):
    tw = d.textlength(text, font=font)
    x0 = (W - tw) / 2 - pad
    d.rectangle([x0, y0, W - x0, y1], fill=NAVY)
    d.text((W / 2, (y0 + y1) / 2), text, font=font, fill=WHITE, anchor='mm')

band(232, 306, '人的資本可視化サーベイ「be-long」', f(7, 36))
band(324, 388, '2026年9月9日（水）　発売開始', f(7, 32))

# ── 下段
d.text((W / 2, 448), 'お試し企業 5社募集：システム使用料が半額（一部門からの導入も可）',
       font=f(6, 23), fill=BLACK, anchor='mm')

im.save(OUT)
print('wrote', OUT, im.size)
