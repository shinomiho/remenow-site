# 止まらない投稿 LP の「写真が表紙」の見本を作る（写真の版の見た目＝reme-post v2 photoOnSlide_ をまねる）
# 写真は AI で作った架空の人物（belong-diagnosis の素材集 s02）。出力：post/img/P-cover.jpg
import sys
from PIL import Image, ImageDraw, ImageFont
SRC = '/Users/mihomatuo/belong-diagnosis/reme-brand-2026-09/100nen-video/media/cast/stills/s02.jpg'
OUT = sys.argv[1] if len(sys.argv) > 1 else 'post/img/P-cover.jpg'
W, H = 1080, 1350
PAPER, NAVY, GOLD, SHADOW = '#F6F1E7', '#1F2A44', '#B8892B', '#E3DCCD'
F7 = '/System/Library/Fonts/ヒラギノ角ゴシック W7.ttc'
F4 = '/System/Library/Fonts/ヒラギノ角ゴシック W4.ttc'
im = Image.new('RGB', (W, H), PAPER)
d = ImageDraw.Draw(im)
m = W * 0.06; fw = W - m * 2; fh = H * 0.68; fx = m; fy = m * 0.9
bw = W * 0.02; sd = W * 0.012
ax, ay, aw, ah = fx + bw, fy + bw, fw - bw * 2, fh - bw * 2
d.rectangle([fx + sd, fy + sd, fx + fw + sd, fy + fh + sd], fill=SHADOW)
d.rectangle([fx, fy, fx + fw, fy + fh], fill='#FFFFFF')
p = Image.open(SRC).convert('RGB')
k = max(aw / p.width, ah / p.height)
p = p.resize((round(p.width * k), round(p.height * k)), Image.LANCZOS)
cx = int(p.width * 0.50)
left = max(0, min(p.width - int(aw), cx - int(aw) // 2)); top = (p.height - int(ah)) // 2
im.paste(p.crop((left, top, left + int(aw), top + int(ah))), (int(ax), int(ay)))
ty = fy + fh + H * 0.03
d.text((m, ty), '朝のひとこと', font=ImageFont.truetype(F7, int(W * 0.032)), fill=GOLD)
ty += H * 0.05
size = int(W * 0.062)
for i, line in enumerate(['お茶をいれる5分で、', '今日の段取りが決まる']):
    d.text((m, ty + i * size * 1.25), line, font=ImageFont.truetype(F7, size), fill=NAVY)
f = ImageFont.truetype(F4, int(W * 0.028))
t = 'あなたのアカウント　1/6'
d.text((W - m - d.textlength(t, font=f), H - H * 0.068), t, font=f, fill=NAVY)
im.resize((540, 675), Image.LANCZOS).save(OUT, quality=86)
print(OUT)
