"""WHY WE STAY の SNS・検索用の画像（1200×630）を作る。記事を足したら build_media.py の前後どちらかで実行"""
import os, subprocess, tempfile, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from build_media import COLUMNS, PICS, NAME, SUB, TAG, ROOT
from PIL import Image
C = '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome'
for slug, title, pic in [(c['slug'], c['title'], PICS[c['slug']]) for c in COLUMNS] + [('top', TAG, '<img src="assets/wwl_shuzai.webp">')]:
    h = f'''<meta charset=utf-8><base href="file://{ROOT}/"><link rel=stylesheet href="https://fonts.googleapis.com/css2?family=Noto+Sans+JP:wght@700&family=Noto+Serif+JP:wght@700&display=block"><style>body{{margin:0;width:1200px;height:630px;background:#111214;color:#fff;font-family:"Noto Sans JP";display:grid;grid-template-columns:500px 700px}}
.l{{padding:52px 44px;display:flex;flex-direction:column;justify-content:space-between}}.n{{font:700 38px "Noto Serif JP"}}.n span{{display:block;margin-top:8px;font-size:22px;color:#C6E22E;}}h1{{font-size:40px;line-height:1.45;margin:0;word-break:auto-phrase}}.r{{overflow:hidden}}.r{{background:#111214;display:flex;align-items:center}}.r>*{{width:700px;height:394px;object-fit:cover}}.r .num{{display:none}}.o{{display:flex;align-items:center;gap:14px;font-size:20px}}.o img{{height:34px;background:#fff;border-radius:4px;padding:6px 10px}}</style>
<div class=l><div class=n>{NAME}<span>{SUB}</span></div><h1>{title}</h1><div class=o><img src="assets/logo_reme.png">株式会社リミー</div></div><div class="r {slug}">{pic}</div>'''
    d = tempfile.mkdtemp(); open(d + '/a.html', 'w').write(h)
    subprocess.run([C, '--headless', '--disable-gpu', '--hide-scrollbars', '--allow-file-access-from-files', '--virtual-time-budget=8000', '--window-size=1200,630', f'--screenshot={d}/a.png', f'file://{d}/a.html'], stderr=subprocess.DEVNULL)
    Image.open(d + '/a.png').convert('RGB').save(os.path.join(ROOT, 'assets', f'wws_og_{slug}.jpg'), quality=86)
    print(slug)
