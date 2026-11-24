"""WHY WE STAY のイラストを墨とからしに塗り替える（原本の緑 → 暗い所は墨、植物はオリーブ）。"""
import os, subprocess, tempfile, numpy as np
from PIL import Image
A = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'assets')
for n in ['hero', 'asa', 'watasu', 'keiei', 'online', 'gyoshu']:
    im = Image.open(os.path.expanduser(f'~/remenow-docs/media/why-we-stay/wws_{n}.png')).convert('RGB').convert('HSV')
    a = np.array(im).astype(float)
    h, s, v = a[..., 0] * 360 / 255, a[..., 1], a[..., 2]
    k = np.clip((h - 75) / 20, 0, 1) * np.clip((215 - h) / 15, 0, 1)
    d = k * np.clip((150 - v) / 40, 0, 1)   # 暗い緑
    b = k * (1 - np.clip((150 - v) / 40, 0, 1))
    h = h + d * (35 - h); s = s * (1 - .88 * d); v = v * (1 - .12 * d)
    h = h + b * (72 - h); s = s * (1 - .35 * b)
    a = np.stack([h * 255 / 360, s, v], -1).clip(0, 255).round().astype('uint8')
    t = os.path.join(tempfile.gettempdir(), n + '.png')
    Image.fromarray(a, 'HSV').convert('RGB').save(t)
    subprocess.check_call(['cwebp', '-quiet', '-metadata', 'none', '-q', '82', '-resize', '1200', '0', t, '-o', os.path.join(A, f'wws_{n}.webp')])
