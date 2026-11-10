#!/usr/bin/env python3
"""お客さま専用ページ（to-C コンサル）を作る。2026-11-10〜

1人1ページ。事業戦略・週ごとの計画・見直しの基準・宿題・渡した指示文・毎週の記録を、全部ここで見られる。
URL は推測されにくい文字列にして、noindex・どこからもリンクしない・sitemap に載せない。
中身が変わったら、下の CUSTOMERS を直して `python3 _build/build_okyaku.py` → 対象の index.html だけ commit → 公開（git archive＋除外リスト）。
URL は変えない（お客さまの手元のリンクがそのまま最新になる）。

毎週の記録は、お客さまのブラウザに保存し、「LINE用にコピー」で しのみほ に送ってもらう形。
"""
import html, os, re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PROMPTS = os.path.expanduser('~/remenow-docs/ai-prompt-shu')

def prompt_body(fname):
    md = open(os.path.join(PROMPTS, fname), encoding='utf-8').read()
    return md.split('---- ここから貼る ----', 1)[1].split('---- ここまで ----', 1)[0].strip()

E = html.escape

CUSTOMERS = [
 {
  'slug': 'web-x00no',
  'name': '大野木 暁子',
  'title': '大野木さんの、3か月の事業戦略',
  'updated': '2026-11-10',
  'course': '事業戦略＋仕組み化（3か月・全6回）',
  'next': '11月13日（金）13:30〜15:00　1回目：3か月後までの事業戦略を一緒に立てる',
  'goals': [('12月はじめまで', 'AIで作れる', True), ('12月', '集客を始める', False), ('3か月後（2月）', '月30万円', False), ('1年後', '月100万円', False)],
  'goal_note': '12月から集客を始めるには、11月中に「AIで、見本になるものを作れる」状態になっていることが前提です。最初の3週間は、勉強ではなく「作って出す」に時間を使います。',
  'heard': [
   '<b>Webデザインを軸に</b>、事業として収入にしていきたい',
   'はじめは<b>バナー制作</b>などから。先々は<b>LP など単価の高い制作</b>を受けたい',
   '知ってもらう場は、<b>ココナラ</b>への作品の掲載と、<b>個人事業主の交流会</b>',
  ],
  'talked': [
   '<b>Web制作を AI でできるように</b>、コツをつかむ',
   '集客と販売は、<b>ココナラと交流会（オフライン・オンライン）</b>で',
   '目標の金額から<b>逆算して</b>、やることを決める。相場と、割に合うかも確かめる',
   '完成度を上げる勉強より、<b>いまできることで売ってみる</b>ことを先に',
   '<b>週ごとに振り返り</b>、反応を見て、伝え方・商品・やり方を直していく',
   'Web制作の販売が思うようにいかなければ、たとえば<b>1か月半</b>で、向いているものに切り替える',
  ],
  'combos': [
   ('A　バナー中心', 'バナー 1枚 5,000円 × 月20枚 ＋ 簡単なLP 5万円 × 4本', '30万円', 'はじめ（実績づくり）'),
   ('B　LP 中心', 'LP 10万円 × 2本 ＋ バナー 1万円 × 10枚', '30万円', '実績が3〜5件できたら'),
   ('C　LP＋月額', 'LP 10万円 × 2本 ＋ 更新・運用の月額 2万円 × 5件', '30万円', '1年後の月100万円につながる形'),
  ],
  'combo_note': '相場の目安（一般的な記事の数字）：バナー1枚 3,000〜10,000円ほど、フリーランスに頼む LP は1万〜30万円ほど。ココナラの実際の出品価格は、宿題で確かめます。ココナラは売上から手数料が引かれるので、手取りで計算し直します。',
  'think': [
   '<b>最初は数で、実績をつくる</b>。バナーや簡単なLPを安めに出して、評価（レビュー）と見本を貯める',
   '<b>実績ができたら単価を上げる</b>。LP や「作ったあとの更新」で、件数を増やさずに売上を上げる',
   '<b>AIで速く作れること</b>が強み。1本にかかる時間を短くするほど、同じ値段でも割に合う',
   '1か月半やってみて、Web制作が合わなければ<b>向いているものに切り替える</b>',
  ],
  'plan': [
   ('1週目', '11/13〜11/19', 'Claude Code を使える状態にする（しのみほと一緒に）／下の指示文で、<b>自分の屋号の LP を1本</b>作ってみる', '自分の LP 1本（最初の見本）', '1人で最初から最後まで作れたか'),
   ('2週目', '11/20〜11/26', '架空のお客さま（例：カフェ・整体・教室）で、<b>LP 2本＋バナー5枚</b>を作る／1本にかかった時間を記録', '見本 LP 3本・バナー5枚', 'LP 1本を何時間で作れるか'),
   ('3週目', '11/27〜12/3', '見本を並べた<b>作品集ページ</b>を作る／ココナラに<b>バナーと LP の2つを出品</b>／交流会で配る自己紹介を用意', '作品集ページ・出品2つ・自己紹介', '出品できたか'),
   ('12月', '12/4〜12/31', '<b>集客を始める</b>：交流会に出る／ココナラの出品を毎週見直す／知り合いに「作っています」と伝える', '最初の受注', '問い合わせ・受注の数／1件の手取り'),
   ('1月前半', '〜1/15ごろ', '反応のよかった商品・伝え方に絞る／レビューをお願いする', 'レビュー・実績', 'どの商品が売れたか'),
   ('1月半ば', '見直しの日', None, None, None),
   ('2月', '3か月後', 'LP の単価を上げる／「作ったあとの更新」を月額で提案する', '<b>月30万円</b>', '月の売上（手取り）／続けられる量か'),
  ],
  'review_day': 'Web制作で続けるか、向いているものに切り替えるかを決める（集客を始めてから約1か月半）',
  'judge': [
   ('受注がある', '続ける。売れた商品に絞り、単価を上げる'),
   ('問い合わせはあるが決まらない', '続ける。値段・見本・説明の言葉を直す（商品ではなく見せ方の問題）'),
   ('問い合わせがほとんど無い', '出す場所を変える（ココナラ以外・交流会の種類）か、<b>向いているものに切り替える</b>'),
   ('作るのがつらい・時間がかかりすぎる', '作り方（指示文）を直す。それでも合わなければ切り替える'),
  ],
  'homework': [
   'ココナラなどで、<b>Web制作（バナー・LP など）がいくらで売られているか</b>を調べておく（気になった出品をいくつかメモ）',
   '1週間のうち、<b>制作と販売に使える時間</b>はどのくらいか',
  ],
  'decide': [
   'ココナラの相場を見て、<b>最初の値段</b>（バナー・LP）',
   '月30万円は A・B・C の<b>どの組み合わせ</b>から始めるか',
   '1週間に<b>使える時間</b>',
   'Claude の有料プランと、Claude Code が入っているか（入っていなければ当日一緒に）',
   '最初の見本にする<b>架空のお客さま3つ</b>',
  ],
  'prompts': [('Web制作の作業場所を、Claude Code に作る', '103_Web制作を受ける作業場所をClaudeCodeに作る.md',
     ['Mac に Claude Code を入れる（Claude の有料プランが必要です。入れ方は 13日に一緒に）',
      'デスクトップなどに作業用のフォルダを1つ作る（例：<code>web-seisaku</code>）',
      'そのフォルダで Claude Code を開き、「指示文をコピー」を押して貼る',
      'Claude が作ったものの一覧を見せて止まります。読んで「OK」と返すと次へ進みます'])],
  'log': [],  # 面談の記録（しのみほが足す）：('11/13', '1回目', '決まったこと')
 },
]

CSS = '''
:root{--bg:#FFF3EE;--card:#fff;--ink:#1F2A44;--sub:#4A5470;--line:#F6D3C8;--accent:#FF7A59;--hl:#FFB199;--soft:#FFE4DB;--ok:#2E9D74}
@media (prefers-color-scheme: dark){:root:not([data-theme="light"]){--bg:#171B2A;--card:#20263A;--ink:#EEF0F6;--sub:#B4BACB;--line:#353D57;--accent:#FF9C80;--hl:#7A4535;--soft:#2B3047;--ok:#7FD8A6;color-scheme:dark}}
:root[data-theme="dark"]{--bg:#171B2A;--card:#20263A;--ink:#EEF0F6;--sub:#B4BACB;--line:#353D57;--accent:#FF9C80;--hl:#7A4535;--soft:#2B3047;--ok:#7FD8A6;color-scheme:dark}
*{box-sizing:border-box}
html{scroll-behavior:smooth;scroll-padding-top:64px}
body{margin:0;background:var(--bg);color:var(--ink);font-family:"Zen Maru Gothic","Hiragino Maru Gothic ProN",sans-serif;font-size:16px;line-height:1.85;padding:0 16px 60px}
.wrap{max-width:820px;margin:0 auto;display:flex;flex-direction:column;gap:16px}
nav{position:sticky;top:0;z-index:5;background:var(--bg);padding:10px 0;display:flex;gap:6px;overflow-x:auto;scrollbar-width:none;border-bottom:1px solid var(--line)}
nav a{flex:none;font-size:13.5px;font-weight:700;color:var(--ink);text-decoration:none;background:var(--card);border:1px solid var(--line);border-radius:999px;padding:4px 12px}
header{padding-top:22px}
.to{margin:0;color:var(--sub);font-weight:700;font-size:14px}
h1{font-size:clamp(24px,5.4vw,34px);font-weight:900;line-height:1.4;margin:4px 0 6px}
.mk{background:linear-gradient(transparent 60%,var(--hl) 60%,var(--hl) 92%,transparent 92%)}
.meta{margin:0;color:var(--sub);font-size:13.5px}
h2{font-size:20px;font-weight:900;margin:18px 0 0;scroll-margin-top:64px}
.card{background:var(--card);border:1px solid var(--line);border-radius:16px;padding:16px 18px;min-width:0}
.card h3{font-size:16px;font-weight:900;margin:0 0 6px}
.next{border:2px solid var(--accent)}
.next b{font-size:17px}
p{margin:0}
.sub{color:var(--sub)}
.small{font-size:13.5px;color:var(--sub)}
ul.ck{list-style:none;margin:0;padding:0}
ul.ck li{padding-left:1.4em;position:relative}
ul.ck li+li{margin-top:4px}
ul.ck li::before{content:"✓";position:absolute;left:0;color:var(--ok);font-weight:900}
.goals{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:8px}
.goals div{background:var(--card);border:1px solid var(--line);border-radius:14px;padding:10px 8px;text-align:center}
.goals small{display:block;font-size:12px;color:var(--sub);font-weight:700;line-height:1.5}
.goals b{font-size:17px;font-weight:900}
.goals .hot{background:var(--ink);border-color:var(--ink)}
.goals .hot small{color:var(--hl)} .goals .hot b{color:var(--bg)}
.tbl{overflow-x:auto}
table{width:100%;border-collapse:collapse;font-size:14px;line-height:1.65;min-width:560px}
th,td{padding:8px 10px;border-bottom:1px solid var(--line);text-align:left;vertical-align:top}
th{font-size:12.5px;color:var(--sub);font-weight:900}
td.m{font-weight:900;white-space:nowrap}
td.m small{display:block;font-weight:500;font-size:12px;color:var(--sub)}
tr.rv td{background:var(--soft)}
ol{margin:0;padding-left:1.4em} ol li+li{margin-top:4px}
code{background:var(--soft);padding:1px 6px;border-radius:5px;font-size:.92em}
.bar{display:flex;justify-content:space-between;align-items:center;gap:10px;flex-wrap:wrap}
button{font:inherit;font-weight:900;border:0;background:var(--accent);color:#fff;border-radius:10px;padding:10px 18px;cursor:pointer}
button.done{background:var(--ok)}
button.ghost{background:transparent;color:var(--ink);border:1.5px solid var(--line)}
button:focus-visible,a:focus-visible,input:focus-visible,textarea:focus-visible{outline:3px solid var(--accent);outline-offset:2px}
pre{margin:12px 0 0;background:var(--soft);border-radius:12px;padding:14px;white-space:pre-wrap;word-break:break-word;font-size:13.5px;line-height:1.7;max-height:55vh;overflow:auto;font-family:ui-monospace,Menlo,monospace}
.rec{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:10px;margin-top:10px}
.rec label{display:flex;flex-direction:column;gap:3px;font-size:13.5px;font-weight:700;color:var(--sub)}
.rec label.w{grid-column:1/-1}
.rec input,.rec textarea{font:inherit;font-size:16px;color:var(--ink);background:var(--bg);border:1.5px solid var(--line);border-radius:10px;padding:8px 10px;min-width:0}
.rec textarea{min-height:64px;resize:vertical}
.row2{display:flex;gap:8px;flex-wrap:wrap;margin-top:10px}
.log{margin-top:14px;display:flex;flex-direction:column;gap:8px}
.log .e{background:var(--soft);border-radius:10px;padding:10px 12px;font-size:14px;white-space:pre-wrap}
footer{margin-top:20px;font-size:12.5px;color:var(--sub)}
@media (max-width:600px){.goals{grid-template-columns:repeat(2,minmax(0,1fr))}.rec{grid-template-columns:minmax(0,1fr)}}
'''

JS = r'''
const F=['week','made','time','shuu','juchu','uri','memo','next'],L={week:'週',made:'作った本数',time:'1本の時間',shuu:'出品・集客',juchu:'問い合わせ・受注',uri:'売上（手取り）',memo:'うまくいった・困った',next:'来週変えること'};
const load=()=>{try{return JSON.parse(localStorage.getItem(KEY)||'[]')}catch(_){return []}};
const val=()=>Object.fromEntries(F.map(k=>[k,document.getElementById('f_'+k).value.trim()]));
const txt=o=>'【毎週の記録】\n'+F.filter(k=>o[k]).map(k=>L[k]+'：'+o[k]).join('\n');
function draw(){const l=load(),box=document.getElementById('log');box.textContent='';l.slice().reverse().forEach(o=>{const d=document.createElement('div');d.className='e';d.textContent=txt(o);box.appendChild(d)})}
function copy(t,b,lab){const ok=()=>{b.textContent='コピーしました';b.classList.add('done');setTimeout(()=>{b.textContent=lab;b.classList.remove('done')},1600)};try{navigator.clipboard.writeText(t).then(ok,()=>prompt('コピーしてください',t))}catch(_){prompt('コピーしてください',t)}}
document.getElementById('save').onclick=e=>{const o=val();if(!F.some(k=>o[k]))return;const l=load();l.push(o);try{localStorage.setItem(KEY,JSON.stringify(l))}catch(_){}F.forEach(k=>document.getElementById('f_'+k).value='');draw();e.target.textContent='保存しました';setTimeout(()=>e.target.textContent='保存',1500)};
document.getElementById('line').onclick=e=>{const o=val(),l=load();copy(txt(F.some(k=>o[k])?o:(l[l.length-1]||{})),e.target,'LINE用にコピー')};
document.querySelectorAll('[data-cp]').forEach(b=>b.onclick=()=>copy(document.getElementById(b.dataset.cp).textContent,b,'指示文をコピー'));
draw();
'''

def ck(items):
    return '<ul class="ck">' + ''.join(f'<li>{x}</li>' for x in items) + '</ul>'

def build(c):
    goals = ''.join(f'<div class="{"hot" if h else ""}"><small>{E(a)}</small><b>{E(b)}</b></div>' for a, b, h in c['goals'])
    combos = ''.join(f'<tr><td class="m">{E(a)}</td><td>{E(b)}</td><td><b>{E(m)}</b></td><td>{E(w)}</td></tr>' for a, b, m, w in c['combos'])
    plan = ''
    for a, d, do, made, chk in c['plan']:
        if do is None:
            plan += f'<tr class="rv"><td class="m">{E(a)}<small>{E(d)}</small></td><td colspan="3"><b>{E(c["review_day"])}</b></td></tr>'
        else:
            plan += f'<tr><td class="m">{E(a)}<small>{E(d)}</small></td><td>{do}</td><td>{made}</td><td>{chk}</td></tr>'
    judge = ''.join(f'<tr><td class="m">{E(a)}</td><td>{b}</td></tr>' for a, b in c['judge'])
    prompts = ''
    for i, (t, f, steps) in enumerate(c['prompts']):
        pid = f'p{i}'
        prompts += f'''<div class="card"><h3>{E(t)}</h3><ol>{''.join(f"<li>{s}</li>" for s in steps)}</ol>
<div class="bar" style="margin-top:12px"><span class="small">指示文（全部コピーして貼る）</span><button type="button" data-cp="{pid}">指示文をコピー</button></div>
<pre id="{pid}">{E(prompt_body(f))}</pre></div>'''
    logs = ''.join(f'<tr><td class="m">{E(d)}</td><td>{E(n)}</td><td>{E(t)}</td></tr>' for d, n, t in c['log']) or '<tr><td colspan="3" class="sub">面談のたびに、決まったことをここに足していきます。</td></tr>'
    nav = [('next', '次回'), ('goal', 'ゴール'), ('memo', '最初の面談'), ('senryaku', '事業戦略'), ('plan', '週ごとの計画'), ('judge', '見直し'), ('homework', '宿題'), ('prompt', '指示文'), ('kiroku', '毎週の記録'), ('mendan', '面談の記録')]
    return f'''<!doctype html><html lang="ja"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="robots" content="noindex,nofollow">
<title>{E(c["title"])}</title>
<link href="https://fonts.googleapis.com/css2?family=Zen+Maru+Gothic:wght@500;700;900&display=swap" rel="stylesheet">
<style>{CSS}</style></head><body>
<div class="wrap">
<header><p class="to">{E(c["name"])} さま 専用ページ</p>
<h1><span class="mk">{E(c["title"])}</span></h1>
<p class="meta">{E(c["course"])}　／　最終更新 {E(c["updated"])}（変わったら、このページを直していきます。URL はこのままです）</p></header>
<nav aria-label="このページの目次">{''.join(f'<a href="#{k}">{E(v)}</a>' for k, v in nav)}</nav>

<h2 id="next">次回の面談</h2>
<div class="card next"><b>{E(c["next"])}</b></div>

<h2 id="goal">ゴール</h2>
<div class="goals">{goals}</div>
<p class="small">{E(c["goal_note"])}</p>

<h2 id="memo">最初の面談（11/10）で話したこと</h2>
<div class="card"><h3>うかがったこと</h3>{ck(c["heard"])}</div>
<div class="card"><h3>お話ししたこと</h3>{ck(c["talked"])}</div>

<h2 id="senryaku">事業戦略：月30万円の組み合わせ</h2>
<div class="card"><div class="tbl"><table><tr><th>組み合わせ</th><th>中身</th><th>月の売上</th><th>向いている時期</th></tr>{combos}</table></div>
<p class="small" style="margin-top:8px">{E(c["combo_note"])}</p></div>
<div class="card"><h3>考え方</h3>{ck(c["think"])}</div>

<h2 id="plan">週ごとの計画</h2>
<div class="card"><div class="tbl"><table><tr><th>いつ</th><th>やること</th><th>できあがるもの</th><th>確かめること</th></tr>{plan}</table></div></div>
<div class="card"><h3>毎週の振り返り（15分・毎週同じ曜日）</h3><p>①今週作ったもの・やったこと　②数字（作った本数・かかった時間・問い合わせ・受注・売上）　③来週変えること1つ。書く場所は下の「<a href="#kiroku">毎週の記録</a>」です。</p></div>

<h2 id="judge">見直しの日の決め方</h2>
<div class="card"><div class="tbl"><table style="min-width:0"><tr><th style="width:36%">そのときの状態</th><th>次にやること</th></tr>{judge}</table></div></div>

<h2 id="homework">次回までの宿題</h2>
<div class="card">{ck(c["homework"])}</div>
<div class="card"><h3>次回、一緒に決めること</h3>{ck(c["decide"])}</div>

<h2 id="prompt">お渡しした指示文</h2>
{prompts}

<h2 id="kiroku">毎週の記録（実績メモ）</h2>
<div class="card"><p class="small">毎週の振り返りのあとに書きます。「保存」でこの端末に残り、「LINE用にコピー」で しのみほ に送れます。保存はこの端末のブラウザの中だけなので、送った分は LINE にも残しておいてください。</p>
<div class="rec">
<label>週（いつからいつ）<input id="f_week" placeholder="例：11/13〜11/19"></label>
<label>作った本数（LP・バナー）<input id="f_made" placeholder="例：LP 1本・バナー 3枚"></label>
<label>1本にかかった時間<input id="f_time" placeholder="例：LP 4時間"></label>
<label>出品・集客でやったこと<input id="f_shuu" placeholder="例：ココナラに出品・交流会1回"></label>
<label>問い合わせ・受注の数<input id="f_juchu" placeholder="例：問い合わせ2・受注1"></label>
<label>売上（手取り）<input id="f_uri" placeholder="例：8,000円"></label>
<label class="w">うまくいったこと・困ったこと<textarea id="f_memo"></textarea></label>
<label class="w">来週変えること（1つ）<input id="f_next"></label>
</div>
<div class="row2"><button type="button" id="save">保存</button><button type="button" class="ghost" id="line">LINE用にコピー</button></div>
<div class="log" id="log"></div></div>

<h2 id="mendan">面談の記録</h2>
<div class="card"><div class="tbl"><table style="min-width:0"><tr><th>日付</th><th>回</th><th>決まったこと</th></tr>{logs}</table></div></div>

<footer>このページは {E(c["name"])} さま専用です。ほかの方には渡さないでください。／しのみほ（四戸美穂）・株式会社リミー</footer>
</div>
<script>const KEY='okyaku-{c["slug"]}-log';{JS}</script>
</body></html>'''

if __name__ == '__main__':
    for c in CUSTOMERS:
        d = os.path.join(ROOT, 'present', c['slug'])
        os.makedirs(d, exist_ok=True)
        open(os.path.join(d, 'index.html'), 'w', encoding='utf-8').write(build(c))
        print('wrote present/%s/index.html' % c['slug'])
