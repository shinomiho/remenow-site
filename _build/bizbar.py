# -*- coding: utf-8 -*-
"""事業の切り替えバー（各LPの一番上に固定。3つの事業を行き来できるようにする）
- 定着診断 /reme/ … build_index.py が bar('reme') を差し込む
- メイ /mei/・事業の続け方 /100nen/ … 手書きのページなので、このスクリプトを実行すると
  <!-- bizbar:start --> 〜 <!-- bizbar:end --> の間を書き換える（無ければ <body> の直後に入れる）
実行: python3 _build/bizbar.py
"""
import os, re
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
HEIGHT = 36   # バーの高さ(px)。各LPの固定ヘッダーはこの分だけ下にずらす

# (キー, リンク, パソコンでの名前, スマホでの短い名前)
ITEMS = [('reme', '../reme/', '人的資本経営 リミー', '人的資本経営'),
         ('mei', '../mei/', 'ESG経営支援 メイ', 'メイ'),
         ('100nen', '../shien', '個人事業のご支援', '個人事業')]


def bar(current):
    links = ''.join(
        f'<a href="{href}"{" aria-current=\"page\"" if key == current else ""}><span class="l">{label}</span><span class="s">{short}</span></a>'
        for key, href, label, short in ITEMS)
    return f'''<!-- bizbar:start -->
<div class="bizbar" role="navigation" aria-label="株式会社リミーの事業">
  <div class="bizbar-in"><a href="../" class="home"><span class="l">株式会社リミー</span><span class="s">トップ</span></a><span class="lbl">事業</span>{links}</div>
</div>
<style>
.bizbar{{position:sticky;top:0;z-index:200;height:{HEIGHT}px;background:#1F2340;font:500 12.5px/{HEIGHT}px "Noto Sans JP","Hiragino Sans",sans-serif}}
.bizbar-in{{max-width:1200px;margin:0 auto;padding:0 16px;display:flex;gap:2px;overflow-x:auto;white-space:nowrap;scrollbar-width:none}}
.bizbar-in::-webkit-scrollbar{{display:none}}
.bizbar a{{color:#C9CCE3;text-decoration:none;padding:0 12px}}
.bizbar a:hover{{color:#fff}}
.bizbar a.home{{color:#fff;font-weight:700;padding-left:0;margin-right:10px}}
.bizbar a[aria-current="page"]{{color:#fff;font-weight:700;box-shadow:inset 0 -3px 0 #fff}}
.bizbar .s{{display:none}}
.bizbar .lbl{{color:#8E92B5;font-size:11px;font-weight:700;letter-spacing:.08em;padding:0 4px 0 12px;border-left:1px solid #3A3F63}}
@media (max-width:600px){{.bizbar .l{{display:none}}.bizbar .s{{display:inline}}.bizbar a{{padding:0 10px}}.bizbar a.home{{margin-right:4px}}.bizbar .lbl{{display:none}}}}
</style>
<!-- bizbar:end -->'''


def apply(path, current):
    p = os.path.join(ROOT, path)
    s = open(p, encoding='utf-8').read()
    b = bar(current)
    if '<!-- bizbar:start -->' in s:
        s = re.sub(r'<!-- bizbar:start -->.*?<!-- bizbar:end -->', lambda m: b, s, count=1, flags=re.S)
    else:
        s = s.replace('<body>', '<body>\n' + b, 1)
    open(p, 'w', encoding='utf-8').write(s)
    print('bizbar ->', path)


if __name__ == '__main__':
    apply('mei/index.html', 'mei')
    apply('100nen/index.html', '100nen')
