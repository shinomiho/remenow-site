"""AIプロンプトの LP・チラシで使う絵（できあがりの見本・図解・人物）。
見本の中身は架空の例。お客さまの情報は入れない。チラシは remenow-docs/flyer-prompt/ に同じファイルを置いて使う。"""
INK, BL, YE, W, PALE, G = '#1F2A44', '#3457C8', '#FFC93C', '#FFFFFF', '#E6ECFA', '#8B95AD'
SKIN, HAIR, LINE = '#F6E7D8', '#55493E', '#C9D3EA'


def svg(w, h, label, body, bg=None):
    r = f'<rect width="{w}" height="{h}" fill="{bg}"/>' if bg else ''
    return f'<svg viewBox="0 0 {w} {h}" role="img" aria-label="{label}" xmlns="http://www.w3.org/2000/svg" style="display:block;width:100%;height:auto">{r}{body}</svg>'


def tx(x, y, t, size=15, fill=INK, w=700, anchor='start'):
    return f'<text x="{x}" y="{y}" font-size="{size}" font-weight="{w}" fill="{fill}" text-anchor="{anchor}">{t}</text>'


def pill(x, y, w, h, t, bg=BL, fg=W, size=13):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{h/2}" fill="{bg}"/>' + tx(x + w / 2, y + h / 2 + size * .36, t, size, fg, 700, 'middle')


def bar(x, y, w, h=6, c=LINE):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{h/2}" fill="{c}"/>'


def check(x, y, r=10, bg=BL, fg=W):
    return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{bg}"/><path d="M{x-r*.5} {y}l{r*.4} {r*.45} {r*.75}-{r*.85}" fill="none" stroke="{fg}" stroke-width="{r*.26}" stroke-linecap="round" stroke-linejoin="round"/>'


def spark(x, y, s=1, c=YE):
    return f'<path transform="translate({x} {y}) scale({s})" d="M0-15l4 11 11 4-11 4-4 11-4-11-11-4 11-4z" fill="{c}"/>'


def sheet(w, h):
    return f'<rect x="1.5" y="1.5" width="{w-3}" height="{h-3}" rx="10" fill="{W}" stroke="{INK}" stroke-width="2.5"/>'


# できあがりの見本（240×150）
def s_kijun():
    rows = ''.join(f'<rect x="12" y="{y}" width="216" height="29" rx="6" fill="{PALE}"/>' + tx(22, y + 20, a, 14, BL) + tx(84, y + 20, b, 14) for y, a, b in ((42, '値引き', 'しない'), (75, '急ぎ', '3日前まで'), (108, '断り方', '理由は1つだけ')))
    return svg(240, 150, '判断基準シートの見本', sheet(240, 150) + pill(12, 11, 128, 24, '判断基準シート') + rows)


def s_tejun():
    rows = ''.join(f'<circle cx="26" cy="{y}" r="11" fill="{BL}"/>' + tx(26, y + 5, n, 13, W, 700, 'middle') + tx(46, y + 5, t, 14) for y, n, t in ((58, '1', '金額を確かめる'), (88, '2', '請求書を作る'), (118, '3', '送って、記録する')))
    return svg(240, 150, '手順書の見本', sheet(240, 150) + pill(12, 11, 92, 24, '手順書') + tx(112, 28, '請求書を出す', 14) + rows)


def s_post():
    return svg(240, 150, '告知の画像と文章の見本', sheet(240, 150) + f'<rect x="12" y="12" width="120" height="126" rx="8" fill="{BL}"/><rect x="12" y="104" width="120" height="34" fill="{YE}"/>' + tx(72, 52, '今月の', 15, W, 700, 'middle') + tx(72, 78, '告知', 25, W, 700, 'middle') + tx(72, 127, '残り3席', 15, INK, 700, 'middle') + pill(144, 14, 84, 24, '告知文', PALE, BL) + bar(144, 52, 84) + bar(144, 68, 70) + bar(144, 84, 80) + bar(144, 100, 56) + check(214, 124, 12))


def s_shindan():
    return svg(240, 150, '7問の診断ツールの見本', sheet(240, 150) + tx(14, 28, '7問の診断', 14, BL) + tx(226, 28, '3 / 7', 13, G, 700, 'end') + bar(14, 36, 212, 7) + bar(14, 36, 90, 7, BL) + tx(14, 68, 'いちばん困っているのは？', 14) + f'<rect x="14" y="80" width="212" height="26" rx="7" fill="{PALE}" stroke="{BL}" stroke-width="2"/>' + tx(26, 98, '時間が足りない', 13) + f'<rect x="14" y="112" width="212" height="26" rx="7" fill="{W}" stroke="{LINE}" stroke-width="2"/>' + tx(26, 130, 'お客さまが増えない', 13))


def robot(x, y, s=1):
    return f'<g transform="translate({x} {y}) scale({s})"><rect x="-3" y="-44" width="6" height="12" fill="{G}"/><circle cy="-47" r="6" fill="{YE}"/><rect x="-32" y="-34" width="64" height="48" rx="14" fill="{BL}"/><rect x="-23" y="-25" width="46" height="28" rx="9" fill="{W}"/><circle cx="-10" cy="-11" r="4.5" fill="{INK}"/><circle cx="10" cy="-11" r="4.5" fill="{INK}"/><rect x="-22" y="18" width="44" height="32" rx="10" fill="{INK}"/></g>'


def s_ai():
    return svg(240, 150, 'AI分身が下書きをしている見本', sheet(240, 150) + robot(52, 84, .95) + f'<rect x="102" y="20" width="126" height="48" rx="11" fill="{PALE}"/>' + tx(114, 40, '今週の下書き', 14) + tx(114, 59, 'できました', 14) + f'<rect x="124" y="80" width="104" height="34" rx="11" fill="{BL}"/>' + tx(176, 103, 'OK', 15, W, 700, 'middle') + tx(102, 137, '週30分で見るだけ', 13, BL))


def s_line():
    phone = f'<rect x="20" y="10" width="72" height="130" rx="11" fill="{INK}"/><rect x="26" y="19" width="60" height="112" rx="5" fill="{PALE}"/><rect x="31" y="27" width="44" height="17" rx="8" fill="{W}"/><rect x="31" y="50" width="48" height="17" rx="8" fill="{W}"/><rect x="31" y="73" width="38" height="17" rx="8" fill="{W}"/><rect x="31" y="96" width="46" height="17" rx="8" fill="{W}"/>'
    days = ''.join(f'<rect x="{106+c*26}" y="{50+r*26}" width="21" height="21" rx="5" fill="{BL if (r*7+c) % 3 == 0 else PALE}"/>' for r in range(3) for c in range(5))
    return svg(240, 150, '公式LINE 1か月分の配信の見本', sheet(240, 150) + phone + tx(106, 36, 'LINE 1か月分', 14, BL) + days)


SAMPLES = {'kijun': s_kijun, 'tejun': s_tejun, 'post': s_post, 'shindan': s_shindan, 'ai': s_ai, 'line': s_line}

BLUSH = '<ellipse cx="-22" cy="-110" rx="7" ry="4.5" fill="#F2B8A0" opacity=".8"/><ellipse cx="22" cy="-110" rx="7" ry="4.5" fill="#F2B8A0" opacity=".8"/>'
SMILE = BLUSH + f'<path d="M-23-131c5-4 10-4 14-1M23-131c-5-4-10-4-14-1" fill="none" stroke="{INK}" stroke-width="2.6" stroke-linecap="round"/><path d="M-21-118c3-6 10-6 13 0M21-118c-3-6-10-6-13 0" fill="none" stroke="{INK}" stroke-width="3" stroke-linecap="round"/><path d="M-11-103q11 13 22 0z" fill="#fff" stroke="{INK}" stroke-width="2.4" stroke-linejoin="round"/>'
WORRY = BLUSH.replace('.8', '.4') + f'<path d="M-23-128l13-5M23-128l-13-5" fill="none" stroke="{INK}" stroke-width="2.6" stroke-linecap="round"/><circle cx="-14" cy="-119" r="3.6" fill="{INK}"/><circle cx="14" cy="-119" r="3.6" fill="{INK}"/><path d="M-9-98c3-4 6-4 9-1s6 3 9-1" fill="none" stroke="{INK}" stroke-width="2.6" stroke-linecap="round"/>'


def woman(x, y, s=1, tilt=0, arm='', face=SMILE):
    return f'''<g transform="translate({x} {y}) scale({s})"><path d="M-78 0c0-58 26-82 78-82s78 24 78 82z" fill="{BL}"/><path d="M-24-80 0-30l24-50z" fill="{W}"/><path d="M-24-80 0-30l-16 16-22-52zM24-80 0-30l16 16 22-52z" fill="#2747AD"/><rect x="-14" y="-104" width="28" height="30" rx="10" fill="#EAD8C6"/><g transform="rotate({tilt} 0 -130)"><path d="M-54-124c-4-46 22-70 54-70s58 24 54 70c-1 16 2 28 6 38-12 6-26 4-34-2l-2-44H-26l-2 44c-8 6-22 8-34 2 4-10 7-22 6-38z" fill="{HAIR}"/><ellipse cy="-128" rx="35" ry="41" fill="{SKIN}"/><path d="M-37-134c0-34 18-48 40-48 20 0 36 16 35 46-14-4-30-14-40-30-6 16-20 28-35 32z" fill="{HAIR}"/>{face}</g>{arm}</g>'''


def laptop(x, y, s=1):
    return f'<g transform="translate({x} {y}) scale({s})"><rect y="-64" width="98" height="62" rx="6" fill="{INK}"/><rect x="11" y="-52" width="42" height="6" rx="3" fill="{YE}"/><rect x="11" y="-38" width="66" height="5" rx="2.5" fill="{G}"/><rect x="11" y="-26" width="52" height="5" rx="2.5" fill="{G}"/><rect x="-12" y="-2" width="122" height="8" rx="4" fill="{G}"/></g>'


def bubble(x, y, w, t, me=False):
    c, f = (BL, W) if me else (PALE, INK)
    return f'<rect x="{x}" y="{y}" width="{w}" height="38" rx="13" fill="{c}"/>' + tx(x + 15, y + 25, t, 16, f)


def hero():
    win = f'''<g><rect x="326" y="26" width="330" height="314" rx="16" fill="{W}" stroke="{INK}" stroke-width="3"/><path d="M326 42a16 16 0 0 1 16-16h298a16 16 0 0 1 16 16v20H326z" fill="{INK}"/><circle cx="348" cy="44" r="6" fill="{YE}"/><circle cx="368" cy="44" r="6" fill="{W}" opacity=".6"/>{tx(392, 50, 'いつもの AI', 15, W)}
{bubble(446, 76, 192, '手順書を作りたい', True)}{bubble(344, 122, 216, 'どの仕事にしますか？')}{bubble(462, 168, 176, '請求書を出す仕事', True)}{bubble(344, 214, 248, '1問ずつ聞きますね')}
<rect x="344" y="270" width="294" height="52" rx="12" fill="#FFF6D6" stroke="{YE}" stroke-width="2.5"/>{check(370, 296, 13, BL)}{tx(394, 302, 'あなたの手順書ができました', 17)}</g>'''
    return svg(680, 370, 'パソコンの前で笑う人と、AI に聞かれて答えるうちに手順書ができる画面', f'<ellipse cx="190" cy="220" rx="170" ry="130" fill="{W}" opacity=".7"/>' + win + f'<rect x="20" y="340" width="310" height="8" rx="4" fill="{INK}"/>' + woman(120, 340, 1.04) + laptop(206, 338, .9) + spark(40, 80, 1) + spark(290, 60, .8, BL) + spark(300, 280, .6))


def nayami():
    tags = ''.join(f'<g transform="rotate({r} {x} {y})"><rect x="{x}" y="{y}" width="{w}" height="40" rx="9" fill="{W}" stroke="{INK}" stroke-width="2.5"/>' + tx(x + w / 2, y + 26, t, 16, INK, 700, 'middle') + '</g>' for x, y, w, r, t in ((344, 26, 170, -4, 'また新しいツール'), (520, 84, 136, 5, '何て頼めば？'), (336, 98, 162, 3, '毎回ゼロから'), (372, 168, 216, -3, 'ネットの例が合わない')))
    arm = f'<path d="M-66-4c-16-44-6-86 12-104" fill="none" stroke="{BL}" stroke-width="26" stroke-linecap="round"/><circle cx="-50" cy="-118" r="14" fill="{SKIN}"/>'
    return svg(680, 280, 'パソコンの前で困っている人のまわりに、毎回ゼロから、また新しいツール、といった悩みが浮かんでいる絵', f'<ellipse cx="220" cy="170" rx="210" ry="120" fill="{W}" opacity=".7"/><rect x="20" y="266" width="640" height="8" rx="4" fill="{INK}"/>' + woman(170, 266, 1.02, 7, arm, WORRY) + laptop(250, 264, .95) + tags)


def step_paste():
    return svg(200, 104, 'コピーのボタンを押して AI に貼る図', f'<rect x="8" y="10" width="88" height="84" rx="9" fill="{W}" stroke="{INK}" stroke-width="2.5"/>' + bar(20, 24, 62, 6, BL) + bar(20, 38, 62) + bar(20, 50, 48) + pill(20, 64, 62, 22, 'コピー', BL, W, 12) + f'<path d="M104 52h22m-8-9l9 9-9 9" fill="none" stroke="{BL}" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"/><rect x="134" y="16" width="58" height="72" rx="9" fill="{INK}"/><circle cx="163" cy="46" r="14" fill="{YE}"/>' + tx(163, 51, 'AI', 13, INK, 700, 'middle') + bar(146, 70, 34, 5, W))


def step_answer():
    return svg(200, 104, 'AI の質問に答えている図', f'<rect x="10" y="10" width="124" height="28" rx="11" fill="{PALE}"/>' + tx(22, 29, 'どの仕事ですか？', 13) + f'<rect x="66" y="42" width="124" height="28" rx="11" fill="{BL}"/>' + tx(78, 61, '請求書の仕事です', 12, W) + f'<rect x="10" y="74" width="100" height="24" rx="10" fill="{PALE}"/>' + tx(22, 91, '次の質問です', 12))


def step_done():
    return svg(200, 104, '自分のものができあがった図', f'<rect x="56" y="6" width="84" height="94" rx="8" fill="{W}" stroke="{INK}" stroke-width="2.5"/>' + bar(68, 20, 44, 7, BL) + bar(68, 38, 60) + bar(68, 50, 52) + bar(68, 62, 60) + check(124, 82, 13) + spark(34, 34, .8) + spark(170, 62, .7, BL))


def step_pick():
    rows = ''.join(f'<rect x="28" y="{y}" width="144" height="24" rx="7" fill="{BL if on else PALE}"/>' + tx(40, y + 17, t, 13, W if on else INK) for y, t, on in ((8, '判断基準シート', False), (38, '手順書', True), (68, '定型文集', False)))
    return svg(200, 104, '作りたいものを名前から選ぶ図', rows + f'<path d="M150 56l6 22 5-8 9 1z" fill="{YE}" stroke="{INK}" stroke-width="2"/>')
