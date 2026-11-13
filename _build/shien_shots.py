"""/shien のカードに載せる「各LPの頭」の画像を撮り直す。
本番 remenow.tokyo の各LPを 1280x800 で撮り、上の帯 36px を除き本文の幅（4:3）で切り出して assets/shien/ に置く。
LPの見た目を変えたら:  python3 _build/shien_shots.py → python3 _build/build_pages.py → 公開
SHIEN に1件足したときも、これで画像ができる。
"""
import os, subprocess, tempfile
from PIL import Image
import build_pages

CHROME = '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome'
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, 'assets', 'shien')
os.makedirs(OUT, exist_ok=True)
tmp = tempfile.mkdtemp()
for href, *_ in build_pages.SHIEN:
    slug = href.strip('/').replace('/', '-')
    png = os.path.join(tmp, slug + '.png')
    subprocess.run([CHROME, '--headless=new', '--disable-gpu', '--hide-scrollbars', '--window-size=1280,800',
                    '--virtual-time-budget=6000', f'--screenshot={png}', f'https://remenow.tokyo/{href}'],
                   stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, check=True)
    Image.open(png).convert('RGB').crop((260, 36, 1040, 621)).save(
        os.path.join(OUT, slug + '.jpg'), quality=82, optimize=True, progressive=True)
    print('shot', slug)
