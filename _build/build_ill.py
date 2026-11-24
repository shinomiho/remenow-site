# -*- coding: utf-8 -*-
"""自社で描いた図（2026-11-24）。ほかの作品を見本にせず、円と線から描く。
もとの ill_*.png（be-long 第10版資料から抽出・利用条件不明）の差し替え用。
実行: python3 _build/build_ill.py → assets/own_*.svg"""
import os
A = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'assets')
NAVY, PUR, SAND, MIST, LAV, SKIN, SKIN2, INK = '#2D2D6B', '#7B3F78', '#E3BE72', '#E7E6F3', '#D9C9DC', '#EDC7A8', '#D9A57F', '#1F2340'


def person(x, y, s, body, hair, skin, flip=1, bun=False, cut=90):
    """横向きの上半身。x,y は首もと、s は大きさ、flip=1 は右向き"""
    b = f'<circle cx="-40" cy="-118" r="19" fill="{hair}"/>' if bun else ''
    return (f'<g transform="translate({x} {y}) scale({s*flip} {s})">'
            f'<path d="M-92 {cut} C-88 40 -56 8 0 8 C54 8 82 40 84 {cut} Z" fill="{body}"/>'
            f'<rect x="-17" y="-30" width="34" height="52" rx="17" fill="{skin}"/>'
            f'<circle cx="4" cy="-72" r="47" fill="{skin}"/><circle cx="52" cy="-66" r="8" fill="{skin}"/>{b}'
            f'<path d="M-46 -66 C-54 -128 10 -140 40 -108 C20 -100 -8 -98 -10 -62 C-14 -44 -38 -44 -46 -66 Z" fill="{hair}"/>'
            f'<path d="M22 -50 Q32 -42 42 -50" fill="none" stroke="{INK}" stroke-width="3.5" stroke-linecap="round"/>'
            f'<circle cx="31" cy="-76" r="4" fill="{INK}"/></g>')


MEDIA = {NAVY: '#1F4D3F', PUR: '#9C4524', MIST: '#EADFC9', LAV: '#D5C8AE', INK: '#23302B'}  # WHY WE STAY の色


def save(name, w, h, label, body):
    if name in ('own_interview.svg', 'own_reason.svg'):
        for a, b in MEDIA.items():
            body = body.replace(a, b)
    with open(os.path.join(A, name), 'w', encoding='utf-8') as f:
        f.write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" role="img" aria-label="{label}">{body}</svg>\n')


def line(x, y, w, c, t=8):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{t}" rx="{t/2}" fill="{c}"/>'


wave = ''.join(f'<rect x="{420+i*15}" y="{425-v/2}" width="7" height="{v}" rx="3.5" fill="{SAND}"/>' for i, v in enumerate([12, 26, 18, 34, 14]))
save('own_interview.svg', 900, 546, '取材で話を聞く2人', f'''<circle cx="450" cy="290" r="235" fill="{MIST}"/>
<path d="M170 60 H400 A26 26 0 0 1 426 86 V150 A26 26 0 0 1 400 176 H300 L262 210 L262 176 H170 A26 26 0 0 1 144 150 V86 A26 26 0 0 1 170 60 Z" fill="#fff" stroke="{NAVY}" stroke-width="5"/>
{line(184,92,200,LAV,12)}{line(184,124,140,LAV,12)}
<path d="M520 104 H712 A26 26 0 0 1 738 130 V172 A26 26 0 0 1 712 198 H660 L642 226 L622 198 H520 A26 26 0 0 1 494 172 V130 A26 26 0 0 1 520 104 Z" fill="{PUR}"/>
{line(530,134,160,'#fff',12)}{line(530,162,96,'#fff',12)}
{person(245,370,1,NAVY,INK,SKIN,1,True)}{person(655,370,1,PUR,'#5A4034',SKIN2,-1)}
<rect x="395" y="398" width="104" height="54" rx="14" fill="{INK}"/>{wave}
<rect x="90" y="452" width="720" height="26" rx="13" fill="{SAND}"/>
<g transform="translate(560 452)"><path d="M-30 -8 L60 -8 L74 -2 L-44 -2 Z" fill="#fff" stroke="{NAVY}" stroke-width="3"/></g>
<rect x="140" y="478" width="18" height="60" fill="{SAND}"/><rect x="742" y="478" width="18" height="60" fill="{SAND}"/>''')

save('own_report_talk.svg', 900, 546, 'レポートをはさんで話す2人', f'''<rect x="60" y="40" width="780" height="440" rx="36" fill="{MIST}"/>
<rect x="340" y="78" width="220" height="286" rx="12" fill="#fff" stroke="{NAVY}" stroke-width="5"/>
{line(366,106,120,NAVY,12)}{line(366,132,168,LAV,8)}
<path d="M366 244 L406 214 L446 226 L486 184 L534 168" fill="none" stroke="{PUR}" stroke-width="7" stroke-linecap="round" stroke-linejoin="round"/>
{''.join(f'<circle cx="{x}" cy="{y}" r="7" fill="{PUR}"/>' for x,y in [(366,244),(406,214),(446,226),(486,184),(534,168)])}
{''.join(f'<rect x="366" y="{276+i*26}" width="{w}" height="14" rx="7" fill="{c}"/>' for i,(w,c) in enumerate([(150,NAVY),(104,SAND),(128,PUR)]))}
{person(200,350,1.05,PUR,'#5A4034',SKIN2,1,False,118)}{person(700,350,1.05,NAVY,INK,SKIN,-1,True,118)}
<rect x="40" y="470" width="820" height="30" rx="15" fill="{SAND}"/>
<g transform="translate(450 470)"><rect x="-26" y="-44" width="44" height="44" rx="8" fill="#fff" stroke="{NAVY}" stroke-width="4"/><path d="M18 -34 a13 13 0 0 1 0 26" fill="none" stroke="{NAVY}" stroke-width="4"/></g>''')

save('own_reason.svg', 900, 620, 'ノートに書き留めた理由', f'''<circle cx="450" cy="310" r="270" fill="{MIST}"/>
<path d="M450 180 C390 140 270 140 190 166 V476 C270 450 390 450 450 490 C510 450 630 450 710 476 V166 C630 140 510 140 450 180 Z" fill="#fff" stroke="{NAVY}" stroke-width="6" stroke-linejoin="round"/>
<path d="M450 180 V490" stroke="{NAVY}" stroke-width="5"/>
{line(236,212,160,LAV,12)}{line(236,248,130,LAV,12)}{line(236,284,168,LAV,12)}{line(236,320,96,LAV,12)}
<path d="M580 420 V290" stroke="{NAVY}" stroke-width="7" stroke-linecap="round"/>
<path d="M580 350 C530 350 512 316 512 290 C556 290 580 316 580 350 Z" fill="{PUR}"/><path d="M580 310 C628 310 648 276 648 246 C602 246 580 276 580 310 Z" fill="{SAND}"/>
{line(530,420,100,LAV,10)}
<g transform="rotate(-38 720 470)"><rect x="590" y="456" width="190" height="28" rx="6" fill="{SAND}"/><path d="M590 456 L556 470 L590 484 Z" fill="{SKIN}"/><path d="M568 465 L556 470 L568 475 Z" fill="{INK}"/><rect x="766" y="456" width="26" height="28" rx="6" fill="{PUR}"/></g>''')

steps = ''.join(f'<rect x="{130+i*165}" y="{640-i*120}" width="150" height="{140+i*120}" rx="10" fill="{c}"/>'
                f'<circle cx="{205+i*165}" cy="{586-i*120}" r="30" fill="#fff" stroke="{NAVY}" stroke-width="6"/>'
                f'<path d="M{191+i*165} {586-i*120} l10 11 l20 -22" fill="none" stroke="{PUR}" stroke-width="7" stroke-linecap="round" stroke-linejoin="round"/>'
                for i, c in enumerate([LAV, SAND, PUR, NAVY]))
save('own_steps.svg', 900, 900, '一段ずつ確かめながら上がる階段', f'<rect x="70" y="110" width="760" height="700" rx="40" fill="{MIST}"/>{steps}{line(100,780,700,INK,10)}')
