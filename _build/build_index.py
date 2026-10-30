# -*- coding: utf-8 -*-
"""定着診断リミーのLP（reme/index.html）生成：_build/index.src.html（LPの設計原本）にサイト固有の要素を差し込む。
2026-10-02 まではトップ（index.html）だった。トップは会社の入口になり、build_pages.py が作る。
原本の相対パス（assets/… service.html など）は、最後に reme/ から見た ../ 付きに書き換える。
実行: python3 _build/build_index.py
下書き: python3 _build/build_index.py --draft  → _build/index.draft.src.html から reme-draft/index.html（noindex・コミットしない）
"""
import os, re, sys
from build_pages import GA, COMPANY, ADDRESS, EMAIL, BOOK_EMBED, BOOK_LINK, GAS, WP_PDF, REP, INCORPORATED, ORG, PERSON, WEBSITE, ldjson
import bizbar
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
INQUIRY = 'https://belong-workers.remeops.workers.dev/public/inquiry'   # 問い合わせ台帳（Cloudflare Workers）
RISK = 'https://reme-risk-diagnosis.pages.dev/'                          # 3分の簡易リスク診断（無料）
DRAFT = '--draft' in sys.argv
src = open(os.path.join(ROOT, '_build', 'index.draft.src.html' if DRAFT else 'index.src.html'), encoding='utf-8').read()
s = src

# ── 「RE:Meとは」Q&A（2026-10-07、10-23 に対話の道具として書き直し）。本文は company.html・faq.html・このLP・要件定義書 limee-ai-diagnosis/01 の記述に合わせる。
#    HTML の節（#about）と FAQPage の JSON-LD を同じ文から作る。料金の金額は書かない（社則）。
ABOUT_QA = [
  ("RE:Me（リミー）は何をするサービスですか",
   "本人と上司が90日ごとに話すきっかけをつくる定着診断です。全社員が30問（約10分）に答えると、本人向けと上司向けのレポートが回答直後に届きます。それをもとに1on1で次の90日の一手を決め、90日後にもう一度測って変化を確かめます。"),
  ("対象はだれですか",
   "対象は従業員全員です。新入社員だけではありません。採用・定着に悩む中小〜中堅企業、人が増えて社長の目が届かなくなった会社、部署ごとに離職のばらつきがある会社などで、会社の規模や上場の有無は問いません。"),
  ("なぜ90日ごとに測るのですか",
   "人の状態は、辞める前から少しずつ動いているからです。90日あれば、診断・レビュー・面談・前進のひとまわりが四半期に収まり、話して決めた一手が効いたかを次の診断で確かめられます。周期は3か月を推奨していますが、回数と間隔は会社が決められます。"),
  ("無料で使える期間はありますか",
   "無償のお試し期間はありません。最初はスターター（診断1回＋90日間の改善フォロー＋結果報告会）から始め、その分は本契約の初回に充当します。無料で使えるのは、30分の個別相談（オンライン）、3分の離職リスク簡易診断、指標定義書（PDF）です。"),
  ("運営会社はどこですか",
   "株式会社リミー（英文表記 ReMe Inc.、東京都豊島区東池袋、2026年10月1日設立・2025年1月より個人事業として開始、代表取締役 四戸美穂）が開発・運営しています。株式会社オルタナのネットワーク向けには、同じ6因子・同じ仕組みを「be-long」の名称で提供しています（販売：株式会社オルタナ／開発・運営：株式会社リミー）。"),
]
FAQPAGE = {"@type": "FAQPage", "@id": "https://remenow.tokyo/reme/#about",
           "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in ABOUT_QA]}
about_html = '''<!-- 12b RE:Meとは -->
<section id="about">
  <div class="wrap">
    <div class="eyebrow">About</div>
    <h2>RE:Meとは</h2>
    <div style="max-width:760px;margin-top:8px;">
''' + ''.join(f'      <details><summary>{q}</summary><p>{a}</p></details>\n' for q, a in ABOUT_QA) + '''      <p class="src" style="margin-top:14px;">会社の詳細は <a href="company.html">会社概要</a>、そのほかの質問は <a href="faq.html">よくある質問</a> をご覧ください。</p>
    </div>
  </div>
</section>

'''

TITLE = 'リミー（RE:Me）｜採用しても、辞めない会社へ。'
DESC = '採用しても、辞めない会社へ。定着診断 リミー（RE:Me）は、本人と上司が90日ごとに話すきっかけをつくる道具です。全社員が10分で答え、本人と上司にレポートが届き、1on1で次の一手を決め、90日後に確かめます。'

# ── head
head_extra = f'''{GA}
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>{TITLE}</title>
<meta name="description" content="{DESC}">
<meta name="keywords" content="リミー,RE:Me,Remenow,四戸美穂,定着診断,1on1,90日サイクル,エンゲージメント,6因子,離職,人的資本">
<link rel="canonical" href="https://remenow.tokyo/reme/">
<meta property="og:type" content="website">
<meta property="og:url" content="https://remenow.tokyo/reme/">
<meta property="og:title" content="{TITLE}">
<meta property="og:description" content="{DESC}">
<meta property="og:image" content="https://remenow.tokyo/ogp.jpg">
<meta property="og:site_name" content="リミー">
<meta property="og:locale" content="ja_JP">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{TITLE}">
<meta name="twitter:description" content="{DESC}">
<meta name="twitter:image" content="https://remenow.tokyo/ogp.jpg">
<link rel="icon" type="image/png" href="favicon.png">
{ldjson(ORG, PERSON, WEBSITE, FAQPAGE)}'''
s = re.sub(r'<head>.*?<link rel="preconnect"', '<head>\n' + head_extra + '\n<link rel="preconnect"', s, count=1, flags=re.S)

# ── nav：ページリンクを追加
s = s.replace('''      <li><a href="#trust">代表</a></li>
      <li><a href="https://remenow.tokyo/inquiry/" class="btn btn-primary">30分個別相談</a></li>''',
'''      <li><a href="representative.html">代表</a></li>
      <li><a href="company.html">会社概要</a></li>
      <li><a href="#contact" class="btn btn-primary">30分個別相談</a></li>''')
s = s.replace('<a href="/" class="logo">', '<a href="index.html" class="logo">')

# ── 動画（YouTube にアップしたら VIDEO_ID を入れる。空なら静止画のまま）
VIDEO_ID = ''
LOCAL_VIDEO = 'assets/reme_shikumi.mp4'   # サイト内に置いたMP4（BGM入り・67秒・2026-10-30 作り直し・冒頭ゆっくり）
VIDEO_VER = '20261030c'   # 動画・サムネを差し替えたら上げる（ブラウザに残った旧版を出さない）
if os.path.exists(os.path.join(ROOT, LOCAL_VIDEO)):
    s = re.sub(r'<!-- VIDEO_SLOT -->.*?</figure>',
               f'<figure><video controls playsinline preload="metadata" poster="assets/video_poster.png?v={VIDEO_VER}" style="width:100%;display:block;border-radius:8px;border:1px solid var(--line);background:#000;"><source src="{LOCAL_VIDEO}?v={VIDEO_VER}" type="video/mp4">お使いのブラウザは動画に対応していません。</video><figcaption>1分でわかる、リミーの仕組み（音声解説つき・約1分）</figcaption></figure>',
               s, count=1, flags=re.S)
elif VIDEO_ID:
    s = re.sub(r'<!-- VIDEO_SLOT -->.*?</figure>',
               f'<div style="position:relative;padding-top:56.25%;border-radius:8px;overflow:hidden;border:1px solid var(--line);"><iframe src="https://www.youtube-nocookie.com/embed/{VIDEO_ID}?rel=0" title="1分でわかる、リミーの仕組み" style="position:absolute;inset:0;width:100%;height:100%;border:0;" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture" allowfullscreen loading="lazy"></iframe></div>',
               s, count=1, flags=re.S)

# ── CTA リンク
s = s.replace('https://remenow.tokyo/inquiry/?type=whitepaper', '#whitepaper')
s = s.replace('https://remenow.tokyo/inquiry/?type=sample', 'service.html#reports')
s = s.replace('https://remenow.tokyo/inquiry/', '#contact')

# ── 指標定義書セクション（開示セクションの直後）
whitepaper = f'''
<!-- 08b 指標定義書 -->
<section id="whitepaper">
  <div class="wrap">
    <div class="grid g2" style="align-items:center;">
      <div>
        <div class="eyebrow">Whitepaper</div>
        <h2>指標定義書 v1.0（PDF・無料）</h2>
        <p class="lead">5指標と定期レビュー参加率・実離職率の計7指標について、定義・算定方法・限界・仮定と、有価証券報告書の記載テンプレートをまとめました。メールアドレスを入力すると、その場でダウンロードできます。</p>
        <ul class="plain" style="font-size:14px;">
          <li>可視化指針（改訂版）が独自指標に求める4点に沿った書式</li>
          <li>各指標の記載テンプレート（空欄に数値を入れるだけ）</li>
          <li>旧因子名との対応表、データ取扱の注記文</li>
        </ul>
      </div>
      <div class="card" style="padding:28px;">
        <form id="wpForm" onsubmit="submitWhitepaper(event)">
          <label for="wpCompany" style="display:block;font-size:13px;font-weight:700;color:var(--navy);margin-bottom:8px;">会社名</label>
          <input type="text" id="wpCompany" required maxlength="200" placeholder="株式会社〇〇" style="width:100%;padding:13px 14px;border:1px solid var(--line);border-radius:6px;font-size:15px;font-family:inherit;outline:none;">
          <label for="wpName" style="display:block;font-size:13px;font-weight:700;color:var(--navy);margin:14px 0 8px;">ご担当者名</label>
          <input type="text" id="wpName" required maxlength="200" placeholder="人事部　山田 太郎" style="width:100%;padding:13px 14px;border:1px solid var(--line);border-radius:6px;font-size:15px;font-family:inherit;outline:none;">
          <label for="wpEmail" style="display:block;font-size:13px;font-weight:700;color:var(--navy);margin:14px 0 8px;">メールアドレス</label>
          <input type="email" id="wpEmail" required maxlength="300" placeholder="example@company.co.jp" style="width:100%;padding:13px 14px;border:1px solid var(--line);border-radius:6px;font-size:15px;font-family:inherit;outline:none;">
          <button type="submit" id="wpBtn" class="btn btn-primary" style="width:100%;justify-content:center;margin-top:16px;">指標定義書を受け取る</button>
          <p style="font-size:12px;color:var(--muted);margin-top:10px;">ご登録のアドレスに、リミーからの案内をお送りすることがあります。いつでも配信停止できます。</p>
        </form>
        <div id="wpDone" style="display:none;">
          <h3 style="font-family:'Noto Sans JP',sans-serif;font-size:16px;color:var(--ink);">ありがとうございます。</h3>
          <p style="font-size:14px;color:var(--muted);">下のボタンからダウンロードできます。</p>
          <a class="btn btn-primary" href="{WP_PDF}" target="_blank" rel="noopener" style="width:100%;justify-content:center;margin-top:14px;">指標定義書 v1.0 を開く（PDF）</a>
        </div>
      </div>
    </div>
  </div>
</section>
<script>
function submitWhitepaper(e) {{
  e.preventDefault();
  var company = document.getElementById('wpCompany').value.trim();
  var name = document.getElementById('wpName').value.trim();
  var email = document.getElementById('wpEmail').value.trim();
  var btn = document.getElementById('wpBtn'); btn.disabled = true; btn.textContent = '送信中...';
  // 会社名・担当者名つきで問い合わせ台帳（Cloudflare Workers）へ。メール配信リストにはGASで登録。
  var lead = fetch('{INQUIRY}', {{ method: 'POST', headers: {{ 'Content-Type': 'application/json' }},
    body: JSON.stringify({{ company: company, name: name, email: email, message: '【指標定義書 v1.0 ダウンロード】会社名：' + company + '／担当者：' + name, source: 'remenow.tokyo/whitepaper' }}) }}).catch(function(){{}});
  var list = fetch('{GAS}' + '?email=' + encodeURIComponent(email) + '&company=' + encodeURIComponent(company) + '&name=' + encodeURIComponent(name) + '&source=remenow.tokyo_whitepaper', {{ mode: 'no-cors' }}).catch(function(){{}});
  Promise.all([lead, list]).then(function(){{
    document.getElementById('wpForm').style.display = 'none';
    document.getElementById('wpDone').style.display = 'block';
  }});
}}
</script>
'''
s = s.replace('<!-- 09 導入で変わること -->', whitepaper + '\n<!-- 09 導入で変わること -->')
s = s.replace('<!-- 13 FAQ -->', about_html + '<!-- 13 FAQ -->')   # 「RE:Meとは」を FAQ の直前に

# ── 最終CTA：予約カレンダーを埋め込む
contact_new = f'''<!-- 14 最終CTA -->
<section id="contact" class="deep">
  <div class="wrap">
    <div class="eyebrow">Contact</div>
    <h2>まず、御社の先行指標を1枚に。</h2>
    <p class="lead" style="color:#D9D6EE;">30分の個別相談（無料・オンライン）で、次の5点を1枚にまとめてお渡しします。ご都合の良い日時をお選びください。</p>
    <div class="grid g2" style="max-width:760px;">
      <ul class="plain" style="font-size:15px;">
        <li>御社で測る対象と、導入方法</li>
        <li>90日サイクルの運用イメージ</li>
        <li>費用感とスケジュール</li>
      </ul>
      <ul class="plain" style="font-size:15px;">
        <li>データの取り扱い範囲</li>
        <li>活用できる補助金・助成金の候補</li>
      </ul>
    </div>
    <div style="margin-top:32px;background:#fff;border-radius:8px;padding:12px;">
      <iframe src="{BOOK_EMBED}" style="border:0;width:100%;height:680px;display:block;border-radius:6px;" title="30分個別相談の予約カレンダー" loading="lazy"></iframe>
    </div>
    <p style="font-size:13px;color:#BDB9D8;margin-top:12px;">カレンダーが表示されない場合は <a href="{BOOK_LINK}" target="_blank" rel="noopener" style="color:#fff;">こちら</a> から直接ご予約ください。日程が合わない方は <a href="contact.html#form" style="color:#fff;">フォーム</a> からどうぞ。</p>
    <div class="actions">
      <a href="{BOOK_LINK}" target="_blank" rel="noopener" class="btn btn-primary" style="background:#FFFFFF;color:var(--navy);">別ウィンドウで予約する</a>
      <a href="#whitepaper" class="btn btn-secondary">指標定義書を受け取る</a>
    </div>
    <div style="margin-top:40px;padding:24px 28px;border:1px solid rgba(255,255,255,.25);border-radius:8px;display:flex;flex-wrap:wrap;align-items:center;gap:16px 28px;">
      <div style="flex:1 1 360px;">
        <div class="eyebrow" style="color:#BDB9D8;">Free Check</div>
        <h3 style="font-family:'Noto Sans JP',sans-serif;font-size:18px;color:#fff;margin:6px 0 6px;">相談の前に、まず3分で。御社の離職リスク簡易診断（無料）</h3>
        <p style="font-size:14px;color:#D9D6EE;margin:0;">いくつかの質問に答えるだけで、いま御社のどこに離職リスクが偏っているかの目安が出ます。結果をもとに個別相談へ進めます。</p>
      </div>
      <a href="{RISK}" target="_blank" rel="noopener" class="btn btn-secondary" style="flex:0 0 auto;">3分で簡易診断する</a>
    </div>
  </div>
</section>
'''
s = re.sub(r'<!-- 14 最終CTA -->.*?</section>\n', contact_new, s, count=1, flags=re.S)
s = s.replace('__BOOK_EMBED__', BOOK_EMBED).replace('__BOOK_LINK__', BOOK_LINK).replace('__RISK__', RISK)   # 下書き側の最終CTAで使う

# ── footer
footer_new = f'''<section style="padding:48px 0;border-top:1px solid var(--line);background:#fff;">
  <div class="wrap">
    <div style="font-size:13px;font-weight:700;color:var(--muted);margin-bottom:14px;">株式会社リミーの、ほかの事業</div>
    <div style="display:flex;flex-wrap:wrap;gap:14px 24px;">
      <a href="mei/" style="text-decoration:none;color:inherit;display:flex;flex-direction:column;gap:2px;padding:14px 20px;border:1px solid var(--line);border-radius:10px;min-width:260px;"><b style="font-size:16px;color:var(--navy);">ESG経営支援ツール メイ</b><span style="font-size:13.5px;color:var(--muted);">ESGの予算を、「来期」から「今期」へ。</span></a>
      <a href="shien.html" style="text-decoration:none;color:inherit;display:flex;flex-direction:column;gap:2px;padding:14px 20px;border:1px solid var(--line);border-radius:10px;min-width:260px;"><b style="font-size:16px;color:var(--navy);">個人事業のご支援</b><span style="font-size:13.5px;color:var(--muted);">コンサル・仕組み・インスタ投稿から選べます。</span></a>
      <a href="index.html" style="align-self:center;font-size:14px;font-weight:700;color:var(--navy);">株式会社リミーの事業を見る →</a>
    </div>
  </div>
</section>
<footer>
  <div class="wrap">
    <div>
      <img src="assets/logo_reme.png" alt="リミー（RE:Me）" style="height:30px;width:auto;display:block;margin-bottom:8px;">
      <div>採用しても、辞めない会社へ。｜90日ごとの人の先行指標</div>
      <div style="margin-top:6px;">{COMPANY}　{ADDRESS}</div>
      <div>CEO &amp; Founder　四戸美穂　{EMAIL}</div>
    </div>
    <ul>
      <li><a href="service.html">サービス内容</a></li>
      <li><a href="news.html">最新情報</a></li>
      <li><a href="works.html">実績</a></li>
      <li><a href="faq.html">よくある質問</a></li>
      <li><a href="representative.html">代表あいさつ</a></li>
      <li><a href="company.html">会社概要</a></li>
      <li><a href="contact.html">お問い合わせ</a></li>
      <li><a href="privacy.html">プライバシーポリシー</a></li>
      <li><a href="terms.html">利用規約</a></li>
      <li><a href="tokushoho.html">特定商取引法に基づく表記</a></li>
      <li><a href="mei/">ESG経営支援ツール メイ</a></li>
      <li><a href="shien.html">個人事業のご支援</a></li>
    </ul>
    <div>© 2026 {COMPANY}</div>
  </div>
</footer>
'''
s = re.sub(r'<footer>.*?</footer>\n', footer_new, s, count=1, flags=re.S)

# ── 残っていた注記コメント
s = s.replace('<!-- TODO(CEO判断): 法人名（株式会社リミー）の表記は登記確認後に差し替え -->\n', '')


assert '#contact' in s and 'id="whitepaper"' in s and BOOK_EMBED in s

# ── 事業の切り替えバー（一番上に固定）。nav はその下に固定する
s = s.replace('nav { position: sticky; top: 0;', f'nav {{ position: sticky; top: {bizbar.HEIGHT}px;', 1)
s = s.replace('<body>', '<body>\n__BIZBAR__', 1)
s = s.replace('</head>', f'<style>html{{scroll-padding-top:{bizbar.HEIGHT + 72}px}}</style>\n</head>', 1)

# ── reme/ に置くので、サイト内の相対パスを ../ 付きに（外部URL・ページ内の # は触らない）
s = re.sub(r'\b(href|src|poster)="(?!https?:|#|/|mailto:|tel:|data:|javascript:|\.\./)([^"]+)"', r'\1="../\2"', s)
s = re.sub(r"url\('(?!https?:|/|data:|\.\./)([^']+)'\)", r"url('../\1')", s)
s = s.replace('__BIZBAR__', bizbar.bar('reme'), 1)   # ../ 書き換えの後に入れる（バーのリンクは最初から ../ 付き）
OUT = 'reme-draft' if DRAFT else 'reme'
if DRAFT:
    s = s.replace('<meta charset="UTF-8">', '<meta charset="UTF-8">\n<meta name="robots" content="noindex,nofollow">', 1)
os.makedirs(os.path.join(ROOT, OUT), exist_ok=True)
open(os.path.join(ROOT, OUT, 'index.html'), 'w', encoding='utf-8').write(s)
print(f'wrote {OUT}/index.html', len(s))
