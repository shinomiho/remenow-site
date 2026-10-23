# -*- coding: utf-8 -*-
"""be-long 説明会（第2回 2026-11-24）のKV画像を生成する。
実行: python3 _build/make_belong_seminar2_kv.py   （リポジトリ直下で）
第1回の belong-seminar-2026-kv.png の日付の行だけを差し替える。
"""
import os
from PIL import Image, ImageDraw, ImageFont

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC = os.path.join(ROOT, 'belong-seminar-2026-kv.png')
OUT = os.path.join(ROOT, 'belong-seminar-2026-11-kv.png')

NAVY = (13, 78, 132)
WHITE = (255, 255, 255)
font = ImageFont.truetype('/System/Library/Fonts/ヒラギノ角ゴシック W6.ttc', 19)

im = Image.open(SRC).convert('RGB')
d = ImageDraw.Draw(im)
d.rectangle([20, 372, 900, 420], fill=WHITE)
text = 'とき：2026年11月24日（火）12：00〜12：45＠オンライン　　参加費：無料'
w = d.textlength(text, font=font)
d.text(((im.width - w) / 2, 384), text, font=font, fill=NAVY)
im.save(OUT)
print(OUT)
