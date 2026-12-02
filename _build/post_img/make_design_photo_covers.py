# （2026-12-02 以降は使わない：LP の P-A〜P-H は reme-post の photoCoverStyled_ で作った本物の画像 _build/post_img/real/ に差し替えた）
# 止まらない投稿：8つのデザインそれぞれに写真を入れ込んだ表紙の見本（LP 用）。
# 仕組み（reme-post v2 の写真が表紙）も、この配置（PHOTO_STYLES）に合わせて作る。
# 出力：post/img/P-A.jpg 〜 P-H.jpg（540x675）。写真は _build/post_img/photos/（Gemini で作った人なしの写真）
import os, sys
from PIL import Image, ImageDraw, ImageFont, ImageOps
HERE = os.path.dirname(os.path.abspath(__file__))
OUT = sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, '..', '..', 'post', 'img')
W, H = 1080, 1350
FONT = '/System/Library/Fonts/'
GW7, GW4, GW6 = FONT + 'ヒラギノ角ゴシック W7.ttc', FONT + 'ヒラギノ角ゴシック W4.ttc', FONT + 'ヒラギノ角ゴシック W6.ttc'
MIN = FONT + 'ヒラギノ明朝 ProN.ttc'
MARU = FONT + 'ヒラギノ丸ゴ ProN W4.ttc'
BRAND = 'アトリエ ミホ'
PHOTOS = {
    'mugs': ('p1_mugs.png', 'マルシェ出店のお知らせ', ['使うたび、', '手になじむ器']),
    'desk': ('p2_desk.png', '教室の準備', ['講座の前に', '決めている3つのこと']),
    'sweets': ('p3_sweets.png', '今週のおやつ', ['午後の焼き菓子で、', '余白をつくる']),
}
USE = {'A': 'mugs', 'B': 'desk', 'C': 'sweets', 'D': 'mugs', 'E': 'desk', 'F': 'sweets', 'G': 'mugs', 'H': 'desk'}

def f(path, size, idx=0):
    return ImageFont.truetype(path, int(size), index=idx)

def photo(name, w, h):
    im = Image.open(os.path.join(HERE, 'photos', PHOTOS[name][0])).convert('RGB')
    return ImageOps.fit(im, (int(w), int(h)), Image.LANCZOS, centering=(0.5, 0.5))

def paste_round(base, im, x, y, r):
    m = Image.new('L', im.size, 0); ImageDraw.Draw(m).rounded_rectangle([0, 0, im.size[0] - 1, im.size[1] - 1], r, fill=255)
    base.paste(im, (int(x), int(y)), m)

def text_lines(d, x, y, lines, font, fill, gap=1.28, align='left', width=None, colors=None):
    for i, t in enumerate(lines):
        tx = x
        if align == 'center':
            tx = x + (width - d.textlength(t, font=font)) / 2
        d.text((tx, y + i * font.size * gap), t, font=font, fill=(colors[i] if colors else fill))
    return y + len(lines) * font.size * gap

def render(key):
    name = USE[key]; lead, title = PHOTOS[name][1], PHOTOS[name][2]
    im = Image.new('RGB', (W, H), 'white'); d = ImageDraw.Draw(im)
    if key == 'A':  # 生成り：写真は角丸、下に題。茶色の小さな印
        im.paste('#F7F2EA', [0, 0, W, H]); d.ellipse([W - 300, -260, W + 260, 300], fill='#EFE4D6'); d.ellipse([-200, H - 260, 240, H + 180], fill='#EFE4D6')
        d.text((86, 70), BRAND, font=f(GW6, 28), fill='#B5764F'); d.line([86, 116, 150, 116], fill='#B5764F', width=4)
        paste_round(im, photo(name, W - 172, 690), 86, 150, 28)
        d.text((86, 885), lead, font=f(GW6, 32), fill='#B5764F')
        text_lines(d, 86, 945, title, f(GW7, 70), '#2F2A26')
        t = 'スワイプして読む →'; ft = f(GW6, 28); d.text((W - 86 - d.textlength(t, font=ft), H - 100), t, font=ft, fill='#B5764F')
    elif key == 'B':  # ノート：方眼に、白い縁の写真とマスキングテープ
        im.paste('#FFFDF6', [0, 0, W, H])
        for x in range(0, W, 40): d.line([x, 0, x, H], fill='#F1ECDD', width=2)
        for y in range(0, H, 40): d.line([0, y, W, y], fill='#F1ECDD', width=2)
        d.rectangle([92, 112, W - 92, 822], fill='#FFFFFF', outline='#E6E0CF', width=2)
        im.paste(photo(name, W - 224, 670), (112, 132))
        d.polygon([(W / 2 - 130, 80), (W / 2 + 130, 92), (W / 2 + 124, 148), (W / 2 - 136, 136)], fill='#FFD966')
        d.rounded_rectangle([86, 870, 240, 920], 25, fill='#1F2A44'); d.text((112, 876), '保存版', font=f(GW7, 28), fill='white')
        ft = f(GW7, 70); y = 950
        d.text((86, y), title[0], font=ft, fill='#1F2A44')
        w2 = d.textlength(title[1], font=ft); d.rectangle([80, y + 90 + 44, 92 + w2, y + 90 + 84], fill='#FFD966')
        d.text((86, y + 90), title[1], font=ft, fill='#1F2A44')
        t = '→ スワイプ'; fs = f(GW7, 28); d.text((W - 86 - d.textlength(t, font=fs), H - 100), t, font=fs, fill='#1F2A44')
    elif key == 'C':  # ポスター：上は写真をいっぱいに、下は黒に白と蛍光
        im.paste('#111111', [0, 0, W, H]); im.paste(photo(name, W, 760), (0, 0))
        d.text((80, 800), BRAND, font=f(GW7, 26), fill='#C9FF3D')
        text_lines(d, 80, 860, title, f(GW7, 78), None, gap=1.22, colors=['#FFFFFF', '#C9FF3D'])
        d.text((80, 1090), lead, font=f(GW4, 32), fill='#BBBBBB')
        d.ellipse([W - 170, H - 170, W - 80, H - 80], fill='#C9FF3D'); d.text((W - 147, H - 158), '→', font=f(GW7, 52), fill='#111111')
    elif key == 'D':  # パステル：丸い写真、まんなかぞろえ
        im.paste('#F6E9E6', [0, 0, W, H]); d.ellipse([-160, -160, 300, 300], fill='#EBCFCA'); d.ellipse([W - 260, H - 360, W + 200, H + 100], fill='#DCE5D8')
        c = photo(name, 640, 640); m = Image.new('L', c.size, 0); ImageDraw.Draw(m).ellipse([0, 0, 639, 639], fill=255)
        d.ellipse([W / 2 - 336, 104, W / 2 + 336, 776], fill='white'); im.paste(c, (int(W / 2 - 320), 120), m)
        fb = f(MARU, 28); d.text(((W - d.textlength(BRAND, font=fb)) / 2, 830), BRAND, font=fb, fill='#B98E88')
        text_lines(d, 0, 890, title, f(MARU, 66), '#8A6A66', align='center', width=W)
        fl = f(MARU, 30); d.text(((W - d.textlength(lead, font=fl)) / 2, 1100), lead, font=fl, fill='#8A6A66')
        t = 'スワイプしてね →'; d.text(((W - d.textlength(t, font=fb)) / 2, H - 110), t, font=fb, fill='#B98E88')
    elif key == 'E':  # 雑誌：細い枠、上に誌名と号、明朝の題
        im.paste('#FBFAF7', [0, 0, W, H]); d.rectangle([40, 40, W - 40, H - 40], outline='#1E1E1E', width=3)
        fh = f(GW4, 24); d.text((80, 74), BRAND, font=fh, fill='#1E1E1E'); t = 'VOL.10'; d.text((W - 80 - d.textlength(t, font=fh), 74), t, font=fh, fill='#1E1E1E')
        d.line([80, 116, W - 80, 116], fill='#1E1E1E', width=2)
        im.paste(photo(name, W - 160, 640), (80, 146))
        text_lines(d, 80, 840, title, f(MIN, 74), '#1E1E1E', gap=1.3)
        d.line([80, 1060, 130, 1060], fill='#C0392B', width=4)
        d.text((80, 1085), lead, font=f(GW4, 30), fill='#1E1E1E')
        t = 'SWIPE →'; d.text((W - 80 - d.textlength(t, font=fh), H - 110), t, font=fh, fill='#1E1E1E')
    elif key == 'F':  # ポップ：青いリボン、黄色い丸、下に青い帯
        im.paste('#FFFFFF', [0, 0, W, H])
        d.polygon([(110, 50), (W - 110, 50), (W - 140, 95), (W - 110, 140), (110, 140), (140, 95)], fill='#3B7BD0')
        t = BRAND + 'の保存版'; fr = f(GW7, 36); d.text(((W - d.textlength(t, font=fr)) / 2, 72), t, font=fr, fill='white')
        paste_round(im, photo(name, W - 160, 620), 80, 180, 24); d.rounded_rectangle([80, 180, W - 80, 800], 24, outline='#1F2A44', width=5)
        fl = f(GW7, 34); t = '＼ ' + lead + ' ／'; d.text(((W - d.textlength(t, font=fl)) / 2, 830), t, font=fl, fill='#E0457B')
        text_lines(d, 0, 890, title, f(GW7, 74), None, align='center', width=W, colors=['#1F2A44', '#3B7BD0'])
        d.ellipse([W - 250, 640, W - 70, 820], fill='#FFD43B'); fs = f(GW7, 40); d.text((W - 226, 700), 'NEW', font=fs, fill='#1F2A44')
        d.rectangle([0, H - 120, W, H], fill='#3B7BD0'); t = 'next →'; fn = f(GW7, 36); d.text((W - 80 - d.textlength(t, font=fn), H - 90), t, font=fn, fill='white')
    elif key == 'G':  # 上品ゴールド：白い台紙に金の二重線、明朝の題
        im.paste('#ECE9E3', [0, 0, W, H]); d.rectangle([60, 60, W - 60, H - 60], fill='#FFFFFF')
        d.rectangle([84, 84, W - 84, H - 84], outline='#C9A75C', width=2); d.rectangle([94, 94, W - 94, H - 94], outline='#C9A75C', width=1)
        im.paste(photo(name, W - 268, 610), (134, 134))
        fl = f(MIN, 34); d.text(((W - d.textlength(lead, font=fl)) / 2, 790), lead, font=fl, fill='#8C6D2C')
        d.line([W / 2 - 120, 846, W / 2 + 120, 846], fill='#C9A75C', width=2)
        text_lines(d, 0, 880, title, f(MIN, 70), '#3A3226', align='center', width=W, gap=1.35)
        fb = f(MIN, 26); d.text(((W - d.textlength(BRAND, font=fb)) / 2, H - 150), BRAND, font=fb, fill='#8C6D2C')
    elif key == 'H':  # 保存版まとめ：上にピンクの帯、下にこげ茶の帯
        im.paste('#FFFFFF', [0, 0, W, H]); d.rectangle([0, 0, W, 110], fill='#D98A80')
        t = '保存版'; fh = f(GW7, 40); d.text(((W - d.textlength(t, font=fh)) / 2, 30), t, font=fh, fill='white')
        paste_round(im, photo(name, W - 160, 600), 80, 150, 20)
        fl = f(GW7, 34); t = '＼ ' + lead + ' ／'; d.text(((W - d.textlength(t, font=fl)) / 2, 790), t, font=fl, fill='#D98A80')
        text_lines(d, 0, 850, title, f(GW7, 72), None, align='center', width=W, colors=['#3A2E2C', '#D98A80'])
        d.rectangle([0, H - 110, W, H], fill='#3A2E2C'); t = '保存して、あとで見返してね'; ff = f(GW7, 32); d.text(((W - d.textlength(t, font=ff)) / 2, H - 78), t, font=ff, fill='white')
    return im

for k in 'ABCDEFGH':
    p = os.path.join(OUT, 'P-' + k + '.jpg')
    render(k).resize((540, 675), Image.LANCZOS).save(p, quality=86)
    print(p)
