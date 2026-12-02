# -*- coding: utf-8 -*-
"""ページ生成（会社のトップ index ／ service / faq / representative / company / contact / news / works / privacy / terms / tokushoho）
2026-10-02〜 トップは会社の入口（3事業：定着診断リミー /reme/・メイ /mei/・人生100年時代の、事業の続け方 /100nen/）。
定着診断のLPは _build/build_index.py が reme/index.html に出す。メイと100nenは手書きのページ（ここでは作らない）。
実行: python3 _build/build_pages.py   （リポジトリ直下で）
共通のnav・footer・head を1か所で管理する。index.html は _build/build_index.py。
"""
import os, re
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

# 法人登記（2026年10月1日目標）が完了したら INCORPORATED = True にして再生成する
INCORPORATED = True
COMPANY = '株式会社リミー' if INCORPORATED else 'リミー'
ADDRESS = '〒170-0013 東京都豊島区東池袋2丁目62番8号 BIGオフィスプラザ池袋1206'  # 契約済み（登記前から使用可）
REP = '代表取締役 四戸美穂' if INCORPORATED else '代表 四戸美穂'
REP_TITLE = '代表取締役　四戸 美穂（Miho Shinohe）' if INCORPORATED else '四戸 美穂（Miho Shinohe）'
ENTITY_ROW = ('<dt>会社名</dt><dd>株式会社リミー（英文表記：ReMe Inc.）</dd>' if INCORPORATED else '<dt>屋号（サービス名）</dt><dd>リミー（RE:Me）</dd><dt>事業形態</dt><dd>個人事業（2026年10月に法人化予定）</dd>')
FOUNDED = '2026年10月1日（2025年1月より個人事業として開始）' if INCORPORATED else '2025年1月'
EMAIL = 'miho.shinohe@remenow.com'
BOOK_EMBED = 'https://calendar.google.com/calendar/appointments/schedules/AcZssZ21DyAxGPOSS3sPLHISz009PLnUrcQ2YzNVMiIFjUfTHGEY7bieWelZd-o8N5877HGsuvsEPLQc?gv=true'
BOOK_LINK = 'https://calendar.app.google/fSD6ZbRYG7FcXkXo7'
GAS = 'https://script.google.com/macros/s/AKfycbx8mMDTyAvhC9tdE1t7XYA2kWTvCYQTcqU02bLOnfwutg0OXOdgye4S6OlyI_smRg1q/exec'
WP_PDF = 'docs/reme-indicator-definitions-v1.0.pdf'

GA = '''<!-- Google tag (gtag.js) -->
<script async src="https://www.googletagmanager.com/gtag/js?id=G-EQ9HFMXHJV"></script>
<script>
  window.dataLayer = window.dataLayer || [];
  function gtag(){dataLayer.push(arguments);}
  gtag('js', new Date());
  gtag('config', 'G-EQ9HFMXHJV');
</script>'''

# site.css の中身から版番号を作る。中身が変わると番号も変わり、ブラウザに残った古い見た目を使わせない
import hashlib
CSS_VER = hashlib.md5(open(os.path.join(ROOT, 'site.css'), 'rb').read()).hexdigest()[:8]

# 会社の構造化データ（Organization）。トップの head に入れる。/reme/ の build_index.py も同じ値を使う（2か所で食い違わせない）
# sameAs はリミー名義の媒体だけ（note・stand.fm・WORK, HUMAN.）。Instagram・Threads・X・@shinomiho100 は to-C「よは活」の媒体なので載せない（2026-10-07）
# LinkedIn の会社ページ URL は 2026-10-07 時点で確認できなかったため未記載。分かったら sameAs に足す
import json
ORG = {
  "@type": "Organization", "@id": "https://remenow.tokyo/#organization",
  "name": "株式会社リミー", "legalName": "株式会社リミー",
  "alternateName": ["RE:Me", "リミー", "ReMe Inc.", "Remenow"],
  "url": "https://remenow.tokyo/",
  "logo": "https://remenow.tokyo/assets/logo_reme.png", "image": "https://remenow.tokyo/ogp.jpg",
  "description": "採用しても、辞めない会社へ。全社員を90日ごとに6つの因子で測る人的資本経営ツール リミー（RE:Me）の開発・運営。ESG経営支援ツール メイ、人生100年時代の事業の続け方も提供。",
  "foundingDate": "2026-10-01",
  "founder": {"@id": "https://remenow.tokyo/representative#person"},
  "address": {"@type": "PostalAddress", "addressRegion": "東京都", "addressLocality": "豊島区", "addressCountry": "JP",
              "postalCode": "170-0013", "streetAddress": "東池袋2丁目62番8号 BIGオフィスプラザ池袋1206"},
  "areaServed": "JP",
  "sameAs": ["https://note.com/femtech_career",
             "https://stand.fm/channels/66d6959706dbc95aee6f7a46",
             "https://www.youtube.com/@reme_humancapital"],
}
PERSON = {
  "@type": "Person", "@id": "https://remenow.tokyo/representative#person",
  "name": "四戸美穂", "alternateName": ["Miho Shinohe"],
  "url": "https://remenow.tokyo/representative", "image": "https://remenow.tokyo/assets/portrait_miho.jpg",
  "jobTitle": "代表取締役", "worksFor": {"@id": "https://remenow.tokyo/#organization"},
  "sameAs": ["https://www.linkedin.com/in/miho-shinohe-aab2188b"],   # 公開プロフィールURL（2026-10-07 LinkedIn の「公開プロフィールとURL」で確認。/in/miho-shinohe は存在しない）
}
WEBSITE = {"@type": "WebSite", "url": "https://remenow.tokyo/", "name": "株式会社リミー", "inLanguage": "ja"}

def ldjson(*nodes):
    """@graph 形式の JSON-LD を <script> ごと返す"""
    return '<script type="application/ld+json">\n' + json.dumps({"@context": "https://schema.org", "@graph": list(nodes)}, ensure_ascii=False, indent=1) + '\n</script>'

def canon(path):
    """正規URL。Cloudflare Pages は /x.html を /x へ 308 で送るため、canonical と sitemap は拡張子なしで書く（2026-10-07）"""
    return 'https://remenow.tokyo/' + (path[:-5] if path.endswith('.html') else path)

def head(title, desc, path, extra=''):
    return f'''<!DOCTYPE html>
<html lang="ja">
<head>
{GA}
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>{title}</title>
<meta name="description" content="{desc}">
<link rel="canonical" href="{canon(path)}">
<meta property="og:type" content="website">
<meta property="og:url" content="{canon(path)}">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:image" content="https://remenow.tokyo/ogp.jpg">
<meta property="og:site_name" content="リミー">
<meta property="og:locale" content="ja_JP">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" type="image/png" href="favicon.png">{extra}
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Noto+Sans+JP:wght@400;500;700&family=Noto+Serif+JP:wght@600;700&display=swap">
<link rel="stylesheet" href="site.css?v={CSS_VER}">
</head>
<body>
'''

NAV = '''<nav class="site">
  <div class="wrap">
    <a href="index.html" class="logo"><img src="assets/logo_reme.png" alt="リミー（RE:Me）"></a>
    <button class="burger" aria-label="メニュー" onclick="document.getElementById('navMenu').classList.toggle('open')"><span></span><span></span><span></span></button>
    <ul id="navMenu">
      <li class="nav-biz"><span class="nav-lbl">事業</span><a href="reme/">人的資本経営 リミー</a><a href="mei/">ESG経営支援 メイ</a><a href="shien.html">個人事業のご支援</a></li>
      <li class="nav-co"><span class="nav-lbl">会社</span><a href="media/" class="nav-media"><small>メディア</small>WHY WE STAY</a><a href="news.html">最新情報</a><a href="company.html">会社概要</a></li>
      <li><a href="contact.html" class="btn btn-primary">お問い合わせ</a></li>
    </ul>
  </div>
</nav>
'''

FOOTER = f'''<footer class="site">
  <div class="wrap">
    <div>
      <a href="index.html" class="logo"><img src="assets/logo_reme.png" alt="リミー（RE:Me）"></a>
      <div>人が辞めない。話が進む。事業が続く。</div>
      <div style="margin-top:6px;">{COMPANY}　{ADDRESS}</div>
      <div>CEO &amp; Founder　四戸美穂　{EMAIL}</div>
    </div>
    <div class="foot-cols">
      <ul>
        <li class="h"><a href="reme/">人的資本経営 リミー</a></li>
        <li><a href="service.html">サービス内容</a></li>
        <li><a href="works.html">実績</a></li>
        <li><a href="reme/gaikoku/">外国人社員がいる会社へ</a></li>
        <li><a href="faq.html">よくある質問</a></li>
        <li><a href="belong/">be-long（オルタナと提供）</a></li>
      </ul>
      <ul>
        <li class="h"><a href="mei/">ESG経営支援ツール メイ</a></li>
        <li><a href="mei/">メイの紹介</a></li>
        <li><a href="https://mei-8aw.pages.dev/" target="_blank" rel="noopener">お試し版</a></li>
      </ul>
      <ul>
        <li class="h"><a href="shien.html">個人事業のご支援</a></li>
        <li><a href="100nen/">事業の続け方（コンサル）</a></li>
        <li><a href="post/">止まらない投稿（インスタ＆スレッズ 自動投稿）</a></li>
        <li><a href="kit/kokuchi/">まとめて告知</a></li>
        <li><a href="kit/line/">止まらない配信（LINE 自動配信）</a></li>
        <li><a href="kit/douga/">止まらない動画（自分の声で動画）</a></li>
        <li><a href="kit/kouza/">止まらない講座（AIで作るUdemy講座）</a></li>
        <li><a href="kit/meishi/">撮るだけ名刺帳（名刺の管理）</a></li>
        <li><a href="kit/nyumon/">AIエージェントの入り口（動画講座）</a></li>
        <li><a href="kit/prompt/">そのまま使えるAIプロンプト</a></li>
        <li><a href="cs/">めんどくさがり屋さんのCS</a></li>
      </ul>
      <ul>
        <li class="h">会社</li>
        <li><a href="media/">メディア「WHY WE STAY」</a></li>
        <li><a href="news.html">最新情報</a></li>
        <li><a href="representative.html">代表あいさつ</a></li>
        <li><a href="company.html">会社概要</a></li>
        <li><a href="contact.html">お問い合わせ</a></li>
      </ul>
    </div>
    <div class="foot-legal"><a href="privacy.html">プライバシーポリシー</a><a href="terms.html">利用規約</a><a href="tokushoho.html">特定商取引法に基づく表記</a><span>© 2026 {COMPANY}</span></div>
  </div>
</footer>
<script src="/kit/ref.js" defer></script>
</body>
</html>
'''

def hero(tag, h1, p=''):
    return f'''<div class="page-hero"><div class="wrap"><div class="eyebrow">{tag}</div><h1>{h1}</h1>{('<p>'+p+'</p>') if p else ''}</div></div>
'''

pages = {}

# ───────────────────────── service
pages['service.html'] = (
 'サービス内容｜リミー（90日ごとの状態計測と人的資本の先行指標）',
 '全社員を90日ごとに6つの因子で測り、本人・上司・経営者に返す。仕組み・6因子の根拠・レポート・5指標の定義。',
 hero('SERVICE', '先に測る。本人に返す。90日で確かめる。', '全社員を90日ごとに6つの因子で測り、辞める予兆と活躍の度合いを、本人・上司・経営者に返します。測った結果は、人的資本経営の指標としても使えます。') + f'''
<section>
  <div class="wrap">
    <div class="eyebrow">How it works</div>
    <h2>回答10分。あとは自動で届きます。</h2>
    <p class="lead">人事の手作業はありません。増える仕事は、招待メールを送ることだけです。</p>
    <div class="grid g4">
      <div class="card"><h3>1. 企業登録・従業員招待</h3><p>会社名とメールを入れると専用URLが発行されます。従業員は氏名とメールを入れるだけで招待メールが届きます。</p></div>
      <div class="card"><h3>2. 30問に回答（約10分）</h3><p>スマホ・PCから。90日ごとに同じ設問で測るため、変化が読めます。設問は状態を聞くもので、感情の告白ではありません。</p></div>
      <div class="card"><h3>3. レポート自動配信</h3><p>本人向けと管理者向け、2種類のレポートが回答直後に届きます。管理者には「今日使える声かけ」が付きます。</p></div>
      <div class="card"><h3>4. KPIが蓄積</h3><p>ダッシュボードに5指標が蓄積。毎月1日・15日のチームレポート、月2回のアクションチェックも自動です。</p></div>
    </div>
  </div>
</section>
<section class="soft" id="reports">
  <div class="wrap">
    <div class="eyebrow">Reports</div>
    <h2>誰に、何が届くか。</h2>
    <div class="grid g3" style="align-items:start;">
      <figure><img class="frame" src="assets/mock_phone.svg" alt="診断画面のイメージ"><figcaption><strong>本人</strong>　回答直後に本人向けレポート。6因子の現在地と、自分でできる次の一歩。</figcaption></figure>
      <figure><img class="frame" src="assets/mock_report.svg" alt="管理者向けレポートのイメージ"><figcaption><strong>管理者</strong>　要注視ラベル、放置した場合の見立て、今日使える声かけ。設問ごとの回答は共有されません。</figcaption></figure>
      <figure><img class="frame" src="assets/mock_dashboard.svg" alt="ダッシュボードのイメージ"><figcaption><strong>経営・人事</strong>　5指標・推移・部署別。経営への報告は集計値で、回答者5名未満の区分は表示しません。</figcaption></figure>
    </div>
    <p class="src">画面イメージ。数値は表示例です。</p>
    <p style="margin-top:16px"><a href="/reme/sample/" class="btn btn-secondary">サンプルレポートを見る</a></p>
  </div>
</section>
<section id="factors">
  <div class="wrap">
    <div class="eyebrow">Six factors</div>
    <h2>辞めないか、だけでは足りない。</h2>
    <p class="lead">負担と支えの両方を見て、初めて「無理なく活躍できているか」が分かります。30問は、厚生労働省『令和元年版 労働経済の分析』でも働きがいを考える枠組みとして紹介されている「仕事の要求度-資源モデル（JD-Rモデル）」に基づき、ワーク・エンゲイジメントの測定で国際的に最も広く使われている尺度（UWES）の知見を踏まえて、独自に設計しています。</p>
    <div class="grid g2" style="align-items:center;">
      <figure><img class="frame" src="assets/fig_6factors.svg" alt="RE:Meの6因子の図（❶自己調整感・❷業務負荷・❸業務適応力・❹心理的安全性・❺組織との共有度・❻行動変容）"></figure>
      <div style="border:1.5px solid var(--accent);background:var(--accent-soft);border-radius:8px;padding:20px 22px;">
        <div class="eyebrow" style="margin-bottom:8px;">厚生労働省の白書でも紹介されている枠組み</div>
        <p style="font-size:15px;"><strong>厚生労働省『令和元年版 労働経済の分析』</strong>は、働きがいを考える前提として「仕事の要求度-資源モデル（JD-Rモデル）」を説明し、その考え方を参考に分析を進めています。RE:Meの30問も、この考え方に基づいています。そこに、ワーク・エンゲイジメント（働きがい）の測定で広く使われている UWES の知見を踏まえ、「辞めないか」だけでなく「活躍できているか」まで見られる6因子にしました。</p>
      </div>
    </div>
    <div class="tablewrap" style="margin-top:32px;">
      <table>
        <tr><th>因子</th><th>測っていること</th><th>主な理論的根拠</th></tr>
        <tr><td><strong>❶自己調整感</strong></td><td>気持ちと体力を、自分で立て直せているか</td><td>JD-Rモデルの個人資源（Xanthopoulou et al., 2007）／リカバリー経験（Sonnentag &amp; Fritz, 2007）</td></tr>
        <tr><td><strong>❷業務負荷</strong></td><td>業務の量と負荷が、続けられる範囲に収まっているか</td><td>JD-Rモデル（Demerouti, Bakker, Nachreiner &amp; Schaufeli, 2001）</td></tr>
        <tr><td><strong>❸業務適応力</strong></td><td>自らの業務に適応しているか</td><td>組織社会化理論（Bauer et al., 2007）</td></tr>
        <tr><td><strong>❹心理的安全性</strong></td><td>安心して意見を出せる関係性にあるか</td><td>Edmondson (1999)</td></tr>
        <tr><td><strong>❺組織との共有度</strong></td><td>組織と自らのミッションを同軸化できているか</td><td>Gallup Q12／社会的サポート理論（Cohen &amp; Wills, 1985）</td></tr>
        <tr><td><strong>❻行動変容</strong></td><td>自己変革に向けての意識と行動は伴っているか</td><td>離脱行動モデル（Hanisch &amp; Hulin, 1990）＋リミー独自設計</td></tr>
        <tr><td><strong>継続定着意思</strong>（アウトカム）</td><td>「ここで続けたい」という意思。6因子の結果として現れる</td><td>離職意図モデル（Mobley, 1977／Tett &amp; Meyer, 1993）</td></tr>
      </table>
    </div>
    <figure style="margin-top:28px;"><img class="frame" src="assets/fig_jdr_uwes.svg" alt="JD-Rモデル（厚生労働省の白書でも紹介）とUWESの知見を踏まえて設計した6因子"><figcaption>負荷と資源を分けて見るJD-Rモデルと、働きがいを測るUWES。この2つの考え方を踏まえて、6因子を独自に設計しています。</figcaption></figure>
    <p class="src">出所：厚生労働省『令和元年版 労働経済の分析』第2-(3)-8図／Schaufeli et al., Work Engagement: A meta-Analysis Using the JD-R Model</p>
  </div>
</section>
<section class="soft" id="kpi">
  <div class="wrap">
    <div class="eyebrow">Disclosure</div>
    <h2>人的資本の5つの指標も、そのまま出せる。</h2>
    <p class="lead">5つの指標には、定義・算定方法・限界・仮定を付けた「指標定義書」が付きます。人的資本可視化指針（改訂版）が独自指標の開示で求めている「定義・算定方法」の明示を踏まえて作っています。開示に使う数値は、貴社の開示方針に沿ってご確認のうえ確定してください。</p>
    <div class="tablewrap">
      <table>
        <tr><th>指標</th><th>定義</th><th>対応する開示領域（ISO 30414 など）</th></tr>
        <tr><td>① エンゲージメントスコア</td><td>6因子の平均（1〜5点）</td><td>Engagement／<a href="https://www.meti.go.jp/policy/economy/jinteki_shihon/index.html" target="_blank" rel="noopener">人材版伊藤レポート2.0</a>「従業員エンゲージメント」</td></tr>
        <tr><td>② 定着率</td><td>継続定着意思3.5以上の割合。実離職率と併記して突合</td><td>Retention／離職率の先行指標</td></tr>
        <tr><td>③ マネジメントアクション実施率</td><td>推奨アクションの実施割合（管理者の自己申告）</td><td>Leadership／プロセス指標</td></tr>
        <tr><td>④ 早期離職リスク検知率</td><td>要注視に該当する割合（低いほど良い）</td><td>Workforce Health &amp; Safety／先行指標</td></tr>
        <tr><td>⑤ 職場環境スコア</td><td>心理的安全性・組織との共有度の平均</td><td>Organizational Culture／「心理的安全性」</td></tr>
      </table>
    </div>
    <div class="grid g2" style="margin-top:28px;align-items:start;">
      <figure><img class="frame" src="assets/mock_document.svg" alt="有価証券報告書の記載イメージ"><figcaption>「記載用テキストをコピー」で、表示中の期間の数値がこの形の文章になります。数値は表示例。</figcaption></figure>
      <div>
        <p style="font-size:15px;">ISO 30414 は各指標の対応領域を定義書に記載します（「準拠」の認証を主張するものではありません）。「SSBJ基準に準拠」とも書きません。書けるのは開示要素へのマッピングまでです。</p>
        <p style="margin-top:14px;"><a class="btn btn-secondary" href="reme/#whitepaper">指標定義書（PDF）を受け取る</a></p>
      </div>
    </div>
  </div>
</section>
<section>
  <div class="wrap">
    <div class="eyebrow">Cycle</div>
    <h2>測ったあとを、仕組みにする。</h2>
    <p class="lead">計測 → 本人・管理者へのレポート → 1on1・改善施策 → 90日後の再計測。PDCAの「C」から始めます。</p>
    <figure><img class="frame" src="assets/fig_pdca.png" alt="Check → Act → Plan → Do"></figure>
    <div class="grid g3" style="margin-top:28px;">
      <div class="card"><h3>スターター</h3><p>診断1回＋90日間の改善フォロー＋結果報告会。「気づいたが、まだ何も変わっていない」状態まで進めて、本契約を判断します。</p></div>
      <div class="card"><h3>本契約（年4回計測）</h3><p>四半期ごとの計測とレポート、ダッシュボード、指標定義書。従業員規模別の定額。スターター分は本契約の初回に充当します。</p></div>
      <div class="card"><h3>やらないこと</h3><p>評価制度の設計、監査・財務・J-SOX対応、貴社システム内での作業には立ち入りません。「人と組織の計測と定着」に専念します。</p></div>
    </div>
  </div>
</section>
<section class="soft">
  <div class="wrap">
    <div class="eyebrow">Data</div>
    <h2>安心して、ありのままを測るために。</h2>
    <ul class="plain" style="font-size:15px;max-width:720px;">
      <li>診断データは人事評価・解雇・懲戒の判断に使いません</li>
      <li>個人の結果が届くのは本人と直属の管理者。会社の人事担当者も管理画面で見られます。経営への報告は集計値です</li>
      <li>回答者5名未満の区分は集計しません</li>
      <li>レポート生成に使うAIへメールアドレスは送らず、送ったデータは学習にも使われません</li>
      <li>販売パートナーは診断データを受領しません</li>
    </ul>
    <div class="tablewrap" style="margin-top:20px;max-width:760px;"><table>
      <tr><th>配信</th><td>診断画面・管理画面は Cloudflare Pages で配信。全通信HTTPS</td></tr>
      <tr><th>処理</th><td>お問い合わせフォーム・集計APIは Cloudflare Workers</td></tr>
      <tr><th>保管</th><td>回答データは Google Workspace 上で暗号化保管（保管時AES-256／通信時TLS1.2以上）。アクセスは運営者のみ、企業管理画面はパスワード認証</td></tr>
      <tr><th>生成</th><td>レポート文面は Anthropic の Claude API で生成。メールアドレスは送らず、送信データはモデルの学習に使われません</td></tr>
      <tr><th>メール</th><td>レポート・通知メールは Resend で配信。Google・Cloudflare・Anthropic・Resend はいずれも米国の事業者です</td></tr>
    </table></div>
    <div style="margin-top:28px;display:flex;gap:14px;flex-wrap:wrap;">
      <a class="btn btn-primary" href="contact.html#book">30分で、御社の先行指標を1枚にする</a>
      <a class="btn btn-secondary" href="faq.html">よくある質問</a>
    </div>
  </div>
</section>
''')

# ───────────────────────── faq
faq_groups = [
 ('サービスについて', [
  ('リミーはどんなサービスですか', '全社員を90日ごとに6因子で測り、辞める予兆と活躍の度合いを、経営判断と有価証券報告書の両方に同じ数字で使える形にする「人的資本の先行指標」です。年1回のサーベイの代わりではなく、四半期の経営判断に間に合う数字を出すためのものです。'),
  ('どんな企業に向いていますか', '人材の採用・定着に悩む中小企業、上場・IPO準備で人的資本の記載が初めて必要になった中堅企業、中途採用が増えて事業部ごとの離職率のばらつきが説明できない企業に向いています。会社の規模や上場の有無にかかわらず、辞める半年前に気づける価値は同じです。'),
  ('一般的なエンゲージメントサーベイと何が違いますか', '測る頻度（90日ごと）、結果を本人にも返すこと、90日後に再計測して打ち手の効果を確かめること、そして5指標に定義書が付いて開示にそのまま使えることです。既存のサーベイと併用している企業も多くあります。'),
  ('人的資本開示のKPIとして有価証券報告書に使えますか', '使えます。エンゲージメントスコア／定着率／マネジメントアクション実施率／早期離職リスク検知率／職場環境スコアの5指標に、定義・算定方法・限界・仮定を付けた指標定義書が付きます。ISO 30414 は対応領域を定義書に記載します（準拠の認証を主張するものではありません）。'),
  ('be-long とは何が違いますか', '中身は同じです。株式会社オルタナと業務提携し、同社のネットワーク向けには「be-long」の名称で提供しています（販売：株式会社オルタナ／開発・運営：株式会社リミー）。be-long でも診断データは株式会社オルタナに共有されません。'),
 ]),
 ('導入・運用', [
  ('現場や管理職の負担は増えませんか', '増えません。従業員は90日ごとに約10分の回答、管理者は届いたレポートを読むだけです。面談や評価制度はそのままです。'),
  ('どのくらいで始められますか', '最短2週間です。企業登録と従業員の招待だけで計測が始まります。'),
  ('まず小さく試せますか', 'スターター（診断1回＋90日間の改善フォロー＋結果報告会）から始められます。スターター分は本契約の初回に充当します。無償のお試しは行っていません。'),
  ('料金はいくらですか', '従業員規模別の定額です。個別相談で、規模に応じた金額をその場でお伝えします。補助金・助成金の活用可能性も整理します（採択・支給を保証するものではありません）。'),
 ]),
 ('データ・セキュリティ', [
  ('従業員が本音で答えますか', '結果は本人にも返ります。設問は「業務量」「上司に質問できるか」「報告の頻度」といった状態を聞くもので、隠す理由がありません。人事評価には使わないことを招待メールにも明記しています。'),
  ('回答内容は評価や査定に使われますか', '使いません。管理者に共有されるのは6因子と継続定着意思のスコアのみで、設問ごとの回答は共有されません。'),
  ('データはどこに、どのくらい保管されますか', '診断画面は Cloudflare Pages、フォーム・集計APIは Cloudflare Workers、回答データは Google Workspace 上に暗号化して保管し、契約終了後は所定の期間内に削除します。レポート生成に使うAIへメールアドレスは送らず、送ったデータは学習にも使われません。詳細はプライバシーポリシーと契約時のデータ取扱説明でご確認いただけます。'),
 ]),
 ('効果', [
  ('離職を必ず防げますか', 'リミーは離職率の改善幅を約束しません。先行指標として、経営が動ける数字を渡します。「なぜ辞めたのか分からない」「もっと早く気づけたかもしれない」という状態を減らすためのものです。'),
  ('平均点や「何点以上なら良い」という基準はありますか', '点数は1〜5点で、高いほど良い状態です。ただ、リミーは平均と比べて良し悪しを決めるためのものではありません。数字が人によって違うのは、人が違うからです。部署の平均が高くても1人だけ低い人がいることがあり、平均だけを見るとその人が見えなくなります。そのため、まず見るのは「その人が前回からどう変わったか」と「気にかけたい人が何人いるか」です。業種ごと・全体の平均は、ご利用の会社が増えて十分な数がそろった段階で、会社が特定されない形でお出しできるようにしていきます。そのときも、会社全体の位置を見るために使い、一人ひとりを平均と比べることはしません。'),
  ('ESGの「S」や投資家対応にも使えますか', '従業員に関する指標を定義付きで用意できます。IRや統合報告書への記載データとして使えますが、指標の選択と説明は貴社の人材戦略に沿って行う必要があります。個別相談で整理します。'),
 ]),
]
faq_html = ''
for g, qs in faq_groups:
    faq_html += f'<h2 style="font-size:20px;margin-top:36px;">{g}</h2>'
    for q, a in qs:
        faq_html += f'<details><summary>{q}</summary><p>{a}</p></details>'
pages['faq.html'] = (
 'よくある質問｜リミー（料金・導入・データの扱い）',
 'リミーへのよくある質問。サーベイとの違い、有価証券報告書への記載、be-long との関係、料金、データの扱い。',
 hero('FAQ', 'よくあるご質問') + f'''
<section><div class="narrow">{faq_html}
<div style="margin-top:40px;display:flex;gap:14px;flex-wrap:wrap;"><a class="btn btn-primary" href="contact.html#book">30分個別相談を予約する</a><a class="btn btn-secondary" href="contact.html">フォームで問い合わせる</a></div>
</div></section>
''')

# ───────────────────────── representative
pages['representative.html'] = (
 '代表あいさつ｜四戸美穂（Miho Shinohe）｜リミー',
 '株式会社リミー 代表取締役 四戸美穂。グローバル企業で25年以上、事業運営・商品開発・サプライチェーンに従事。「定着しない現場」を見てきた立場で6因子を設計。',
 hero('REPRESENTATIVE', '定着しない現場を見てきた人間が、設計しています。') + f'''
<section>
  <div class="wrap">
    <div class="grid" style="grid-template-columns:200px 1fr;gap:40px;align-items:start;">
      <div><img src="assets/portrait_miho.jpg" alt="四戸美穂" style="width:200px;height:200px;object-fit:cover;object-position:top;border-radius:50%;border:1px solid var(--line);"><p style="margin-top:12px;font-size:14px;"><strong>四戸 美穂</strong><br>株式会社リミー 代表取締役<br>株式会社オルタナ 総研フェロー / 人材・教育部門担当</p></div>
      <div>
        <p>私はこれまで25年以上、大手外資系企業で働いてきました。いわゆる「即戦力」として成果を求められる環境で、事業・組織・プロジェクトに携わってきました。</p>
        <p style="margin-top:14px;">しかし51歳のとき、正社員としてのキャリアを終え、再び採用市場に立ったことで、別の現実を知ることになります。経験が広すぎること、即戦力として100％一致しないこと、離職期間があること。こうした理由から、能力や実績とは関係なく、多くの選考で前に進むことができませんでした。</p>
        <p style="margin-top:14px;">また、やっと入社できた現場でも、入社後のフォローや設計がないことで、本来発揮できるはずの力が活かされない場面を経験しました。この経験から、採用の課題は「採るかどうか」ではなく、「採用後にどう支えるか」にあると強く感じるようになりました。</p>
        <p style="margin-top:14px;">リミーは、人の状態を90日ごとに測り、結果が業績に出る前に手を打てる状態をつくるためのサービスです。人の違いを理由に活躍の機会が閉じられてしまうことを防ぎ、企業と人が共に前に進める環境をつくります。</p>
        <p style="margin-top:14px;"><strong>私たちは、人の違いを否定しません。しかし、その違いが、活躍の機会を奪ってしまうことは否定します。</strong></p>
      </div>
    </div>
  </div>
</section>
<section class="soft">
  <div class="wrap">
    <div class="eyebrow">Career</div>
    <h2>キャリア概要</h2>
    <p class="lead">Hewlett-Packard・Crocs・西友（Walmart Japan）・Delivery Hero・Uber Eats など、グローバル外資系企業にて約25年間、事業マネジメント・商品開発・サプライチェーン・プロジェクト推進に従事。P/L管理から海外本社連携まで、バリューチェーン全体を横断した実務経験を持つ。</p>
    <div class="tablewrap"><table>
      <tr><th>2026.5 —</th><td>株式会社オルタナ 総研フェロー / 人材・教育部門担当。一般社団法人サステナ経営協会も兼務。ESG経営・人的資本領域の事業推進、be-long の設計・開発</td></tr>
      <tr><th>2025.1 —</th><td>リミー 代表（2026年10月 株式会社リミーとして法人化、代表取締役）。90日ごとの状態計測と人的資本の先行指標を提供。6因子モデルを設計</td></tr>
      <tr><th>2022 — 2023</th><td>Uber Eats Japan　Procurement Manager。グロッサリー配送の新規事業立ち上げ。1,000SKUのアソート最適化、海外本社との折衝</td></tr>
      <tr><th>2021 — 2022</th><td>Delivery Hero Japan　カテゴリーマネージャー。Qコマース事業立ち上げ支援、物流SOP構築、業務標準化</td></tr>
      <tr><th>2016 — 2021</th><td>西友（Walmart Japan）　PB「みなさまのお墨付き」酒類・飲料部門 開発統括／FP&amp;A。約500SKUを管理し、データ分析に基づく商品開発で1SKUの利益を年間3億円改善</td></tr>
      <tr><th>2008 — 2016</th><td>Crocs Japan　商品開発リーダー。需要予測・在庫計画・S&amp;OP運営・ERP導入。在庫日数を90日から30日へ</td></tr>
      <tr><th>2000 — 2008</th><td>Hewlett-Packard Japan　Procurement Manager。決済プロセス導入、グローバル標準と日本商習慣の調整</td></tr>
      <tr><th>1996 — 2000</th><td>京セラオプテック／オリンパス光学工業　海外営業</td></tr>
      <tr><th>— 1996</th><td>渡米し、Community College of Southern Nevada（現 College of Southern Nevada、米国ネバダ州）に在籍、ホテル経営学を専攻</td></tr>
    </table></div>
    <h3 style="margin-top:32px;">社会活動</h3>
    <p style="font-size:15px;">350.org Japan ボランティアクルー（気候変動・再生可能エネルギーに関する市民向け講座の講師）／Climate Reality Project Japan Leader。人的資本経営とESG経営は、企業が社会と共に持続可能であるためのアプローチとして一体のものと考えています。</p>
  </div>
</section>
<section>
  <div class="wrap">
    <div class="eyebrow">Mission / Vision / Value</div>
    <div class="grid g3">
      <div class="card"><h3>Mission｜使命</h3><p>人の違いによって、活躍の機会が失われない社会をつくる。</p></div>
      <div class="card"><h3>Vision｜目指す社会</h3><p>経験や年齢、ジェンダーに関係なく、採用後も共に活躍し続けられることが当たり前の社会。</p></div>
      <div class="card"><h3>Value｜大切にする価値観</h3><p>採用はゴールではなく、スタートである／ミスマッチを個人の問題にしない／感覚ではなく「仕組み」で人と企業を支える</p></div>
    </div>
  </div>
</section>
''')

# ───────────────────────── company
pages['company.html'] = (
 f'会社概要｜{COMPANY}',
 f'{COMPANY}の会社概要。人的資本の先行指標「RE:Me（リミー）」の開発・運営。株式会社オルタナと業務提携（be-long）。',
 hero('COMPANY', '会社概要') + f'''
<section><div class="narrow legal">
  <dl>
    {ENTITY_ROW}
    <dt>代表者</dt><dd>{REP_TITLE}</dd>
    <dt>所在地</dt><dd>{ADDRESS}</dd>
    <dt>設立・開始</dt><dd>{FOUNDED}</dd>{'<dt>資本金</dt><dd>100万円</dd>' if INCORPORATED else ''}
    <dt>事業内容</dt><dd>・<a href="reme/">人的資本経営ツール「リミー」</a>の開発・運営（全社員を90日ごとに6つの因子で測り、辞める予兆と活躍の度合いを本人・上司・経営者に返す。測った結果は人的資本の指標としても使える。株式会社オルタナのネットワーク向けには「<a href="belong/">be-long</a>」の名称で提供）<br>・<a href="mei/">ESG経営支援ツール「メイ」</a>の開発・運営（サステナビリティ推進部・ESG担当者が、役員会と稟議でそのまま使える一言と根拠を1枚にまとめるためのツール。根拠は法令と官公庁の統計）<br>・<a href="shien.html">個人事業のご支援</a>（個人事業主・経営者向け。休んでも止まらない、経営者が抜けても回る事業の形に整えるコンサルティング「人生100年時代の、事業の続け方」、顧客管理を AI で回す仕組み「めんどくさがり屋さんのCS」、インスタ投稿の自動化「止まらない投稿」）<br>・上記に関連する研修・登壇<br>※評価制度の設計、監査・財務・J-SOX対応、開示文書の代筆は行いません（専門家・監査法人と連携）</dd>
    <dt>連絡先</dt><dd><a href="contact.html">お問い合わせフォーム</a>／{EMAIL}</dd>
    <dt>業務提携先</dt><dd>・<a href="https://www.alterna.co.jp/" target="_blank" rel="noopener">株式会社オルタナ</a>（be-long の販売パートナー。開発・運営は株式会社リミー）<br>・一般社団法人サステナ経営協会</dd>
    <dt>主な対象</dt><dd>人的資本経営 リミー：採用・定着に悩む中小〜中堅企業<br>ESG経営支援ツール メイ：サステナビリティ推進部・ESG担当のいる中堅企業<br>人生100年時代の、事業の続け方：個人事業主・経営者</dd>
  </dl>
  <div style="margin-top:36px;display:flex;align-items:center;gap:18px;flex-wrap:wrap;border:1px solid var(--line);border-radius:8px;padding:20px 24px;background:var(--soft);">
    <img src="assets/logo_alterna.png" alt="alterna" style="height:24px;"><span style="color:var(--accent);font-weight:700;">×</span><img src="assets/logo_reme.png" alt="リミー" style="height:32px;"><span style="color:var(--muted);">＝</span><a href="belong/"><img src="assets/logo_belong.png" alt="be-long" style="height:24px;display:block;"></a>
    <span style="font-size:13px;color:var(--muted);">同じ6因子・同じ仕組みを、オルタナのネットワーク向けには be-long の名称で提供しています。<a href="belong/">be-long の紹介ページ</a></span>
  </div>
</div></section>
''')

# ───────────────────────── contact
pages['contact.html'] = (
 'お問い合わせ｜株式会社リミー',
 '株式会社リミーへのお問い合わせ。人的資本経営 リミー・ESG経営支援ツール メイ・人生100年時代の事業の続け方について、フォームまたは30分の個別相談で受け付けています。',
 hero('CONTACT', 'お問い合わせ', '人的資本経営 リミー・ESG経営支援ツール メイ・人生100年時代の、事業の続け方。どの事業についても、こちらで受け付けています。') + f'''
<section id="book">
  <div class="wrap">
    <div class="eyebrow">Book a meeting</div>
    <h2>30分個別相談（無料・オンライン）</h2>
    <p class="lead">代表 四戸美穂が直接お話しします。ご都合の良い日時をお選びください。人的資本経営 リミーの場合は、測る対象と導入方法・90日サイクルの運用イメージ・費用感を1枚にまとめてお渡しします。</p>
    <div style="max-width:900px;background:#fff;border:1px solid var(--line);border-radius:8px;padding:12px;">
      <iframe src="{BOOK_EMBED}" style="border:0;width:100%;height:720px;display:block;border-radius:6px;" title="30分個別相談の予約カレンダー" loading="lazy"></iframe>
    </div>
    <p class="src">カレンダーが表示されない場合は <a href="{BOOK_LINK}" target="_blank" rel="noopener">こちら</a> から直接ご予約ください。</p>
  </div>
</section>
<section class="soft" id="form">
  <div class="wrap">
    <div class="grid g2" style="align-items:start;">
      <div>
        <div class="eyebrow">Inquiry</div>
        <h2>フォームでのお問い合わせ</h2>
        <p class="lead">資料のご請求、導入のご相談、登壇・取材のご依頼など。通常2〜3営業日以内にご返答いたします。</p>
        <p style="font-size:14px;"><a href="reme/#whitepaper">指標定義書（PDF）はこちらから受け取れます</a></p>
        <p style="font-size:14px;margin-top:8px;"><a href="https://reme-risk-diagnosis.pages.dev/" target="_blank" rel="noopener">3分の簡易診断（無料）</a></p>
      </div>
      <div class="form" style="background:#fff;border:1px solid var(--line);border-radius:8px;padding:28px;">
        <form id="inquiryForm">
          <label>どの事業について</label><select name="topic" style="width:100%;padding:10px;border:1px solid var(--line);border-radius:4px;font-size:15px;background:#fff;"><option value="">選んでください</option><option>人的資本経営 リミー（be-long を含む）</option><option>ESG経営支援ツール メイ</option><option>人生100年時代の、事業の続け方</option><option>その他（登壇・取材など）</option></select>
          <label>会社名</label><input type="text" name="company" placeholder="株式会社〇〇">
          <label>お名前<span class="req">必須</span></label><input type="text" name="name" required maxlength="200">
          <label>メールアドレス<span class="req">必須</span></label><input type="email" name="email" required maxlength="300">
          <label>お問い合わせ内容<span class="req">必須</span></label><textarea name="message" required maxlength="5000" placeholder="導入を検討したい、資料が欲しい、など"></textarea>
          <button type="submit" class="btn btn-primary" id="inquirySubmit" style="width:100%;justify-content:center;margin-top:18px;">送信する</button>
          <p class="note">送信いただいた内容は、プライバシーポリシーに基づき管理します。</p>
          <p id="inquiryError" style="display:none;color:var(--warn);font-size:13px;margin-top:12px;white-space:pre-line;"></p>
        </form>
        <div id="inquirySuccess" style="display:none;padding:24px 8px;">
          <h3>お問い合わせを受け付けました</h3>
          <p style="font-size:14px;">2営業日以内に、四戸美穂よりご返信いたします。確認メールを送信しましたので、迷惑メールフォルダもご確認ください。お急ぎの場合は {EMAIL} まで。</p>
        </div>
      </div>
    </div>
  </div>
</section>
<script>
(function() {{
  var INQUIRY_ENDPOINT = 'https://belong-workers.remeops.workers.dev/public/inquiry';
  var form = document.getElementById('inquiryForm'); if (!form) return;
  var btn = document.getElementById('inquirySubmit'), errEl = document.getElementById('inquiryError'), successEl = document.getElementById('inquirySuccess');
  form.addEventListener('submit', async function(e) {{
    e.preventDefault(); errEl.style.display = 'none'; btn.disabled = true; var originalLabel = btn.textContent; btn.textContent = '送信中...';
    var data = {{ company: form.company.value.trim(), name: form.name.value.trim(), email: form.email.value.trim(), message: (form.topic.value ? '【' + form.topic.value + '】\n' : '') + form.message.value.trim(), source: 'remenow.tokyo/contact' }};
    try {{
      var controller = new AbortController(); var timer = setTimeout(function(){{ controller.abort(); }}, 20000);
      var res = await fetch(INQUIRY_ENDPOINT, {{ method: 'POST', headers: {{ 'Content-Type': 'application/json' }}, body: JSON.stringify(data), signal: controller.signal }});
      clearTimeout(timer); var json = await res.json();
      if (!res.ok || !json.success) throw new Error(json.error || '送信に失敗しました');
      form.style.display = 'none'; successEl.style.display = 'block'; successEl.scrollIntoView({{ behavior: 'smooth', block: 'center' }});
    }} catch (err) {{
      btn.disabled = false; btn.textContent = originalLabel;
      var msg = err && err.name === 'AbortError' ? '通信タイムアウトが発生しました。ネットワークをご確認の上、もう一度お試しください。' : (err && err.message) ? err.message : '送信エラーが発生しました。時間をおいて再度お試しください。';
      errEl.textContent = msg + '\\n\\nお急ぎの場合は {EMAIL} へ直接メールをお送りください。'; errEl.style.display = 'block';
    }}
  }});
}})();
</script>
''')

# ───────────────────────── news（KV画像・動画を埋め込んだカード）
def news_card(date, tag, title, body, meta, img, link, link_label, video=None, img_pos='center', extra='', link2=None, link2_label=None, link2_primary=False):
    _ext = ' target="_blank" rel="noopener"' if link.startswith('http') else ''
    media = (f'<video controls preload="none" poster="{img}" style="width:100%;display:block;border-radius:6px;background:#000;"><source src="{video}" type="video/mp4">お使いのブラウザは動画に対応していません。</video>' if video
             else f'<a href="{link}"{_ext}><img src="{img}" alt="{title}" style="width:100%;display:block;border-radius:6px;object-fit:cover;object-position:{img_pos};aspect-ratio:16/9;"></a>')
    ext1 = ' target="_blank" rel="noopener"' if link.startswith('http') else ''
    btns = f'<a class="btn btn-secondary" href="{link}"{ext1}>{link_label}</a>'
    if link2:
        ext = ' target="_blank" rel="noopener"' if link2.startswith('http') else ''
        cls = 'btn-primary' if link2_primary else 'btn-secondary'
        btns += f'<a class="btn {cls}" href="{link2}"{ext}>{link2_label}</a>'
    btns = f'<div style="margin-top:12px;display:flex;flex-wrap:wrap;gap:10px;">{btns}</div>'
    return f'''<article class="news">
    <div class="news-media">{media}</div>
    <div class="news-body">
      <div class="eyebrow">{date}　{tag}</div>
      <h3>{title}</h3>
      <p style="font-size:15px;">{body}</p>
      <p style="font-size:13px;color:var(--muted);margin-top:8px;">{meta}</p>{extra}
      {btns}
    </div>
  </article>'''

TRIAL_BOX = '''
      <div style="margin-top:14px;padding:16px 18px;border-radius:6px;background:var(--soft);border:1px solid var(--line);">
        <div style="font-weight:700;color:var(--navy);">お試し企業さま 5社募集中｜システム使用料が半額</div>
        <p style="font-size:15px;margin-top:6px;">立ち上げの時期に実際に使っていただき、ご意見をいただける企業さまを5社募集します。全従業員が対象でなくても、一部門だけのサーベイでも構いません。ご関心があれば、まずはお声がけください。</p>
      </div>'''

pages['news.html'] = (
 '最新情報｜リミー（株式会社リミー設立／be-long発売開始／オルタナ業務提携／登壇・出展）',
 'リミーの最新情報。株式会社リミーの設立、人的資本可視化サーベイ「be-long」の発売開始、お試し企業5社の募集、登壇・出展など。',
 hero('NEWS', '最新情報') + '<section><div class="wrap">' +
 news_card('2026.10.01', 'Company', '株式会社リミーを設立しました',
  '2025年1月から個人事業として運営してきたリミーは、2026年10月1日、株式会社リミーとして法人化しました。「採用しても、辞めない会社へ。」をかかげ、全従業員の状態を90日ごとに計測し、会社が自分で回せる定着の仕組みづくりを支援していきます。今後ともどうぞよろしくお願いいたします。',
  '商号：株式会社リミー　代表取締役：四戸美穂　設立：2026年10月1日　所在地：東京都豊島区東池袋',
  'company-2026-kv.png', 'company.html', '会社概要を見る') +
 news_card('2026.09.09', 'Release', '人的資本可視化サーベイ「be-long」発売開始',
  '人的資本は、開示の前に計測を──株式会社オルタナ監修・販売、株式会社リミー開発・運営による人的資本可視化サーベイ「be-long」の販売を、2026年9月9日より開始しました。全従業員を対象に30問（所要10分）で組織の状態を6つの因子で計測し、個人向け・管理職向けのレポートと組織ダッシュボードをお返しします。90日ごとに再計測することで、打ち手の効果を数字で追えます。',
  '監修・販売：株式会社オルタナ　開発・運営：株式会社リミー　発売：2026年9月9日（水）',
  'belong-release-2026-kv.png', 'https://www.alterna.co.jp/175382/', 'オルタナの記事を見る',
  extra=TRIAL_BOX, link2='contact.html#book', link2_label='お試し企業について相談する', link2_primary=True) +
 news_card('2026.09.09', 'Seminar', '株式会社オルタナと業務提携／be-long オンライン説明会を開催',
  'サステナビリティ専門メディア「オルタナ」を発行する株式会社オルタナと業務提携しました。リミーが開発・運営する人的資本経営支援プラットフォーム「be-long」を、オルタナが販売パートナーとして提供する体制です。be-long は、全従業員を対象に組織の状態を6つの因子で計測し、90日ごとの再計測で施策の効果を追うプラットフォームです。',
  '開催日：2026年9月9日（水）12:00〜12:45　会場：オンライン（参加無料）　登壇：森摂（株式会社オルタナ 代表取締役社長）／四戸美穂（株式会社リミー 代表取締役）',
  'belong-seminar-2026-kv.png', 'https://peatix.com/event/5146234', 'Peatix の告知ページ（受付終了）') +
 news_card('2026.07.13 — 08.31', 'On-demand talk', '「PMI日本フォーラム2026」スポンサー講演をオンデマンド配信',
  '講演タイトル：感情論を排した組織構造化マネジメント ― 90日サイクルの離職を『仕組み』で防ぐプロジェクト手法 ―。登壇：四戸美穂。下の動画は講演の予告編です。',
  '配信期間：2026年7月13日（月）〜8月31日（月）',
  'thumbnail_pmi.png', 'https://pmi-japan.eventos.tokyo/web/portal/426/event/15601/module/booth/430877/415575', '講演ページを見る', video='pmi-pr.mp4') +
 news_card('2026.07.11 — 08.31', 'Sponsor', '「PMI日本フォーラム2026」にオンライン展示スポンサーとして参加',
  'PMI日本支部主催「PMI日本フォーラム2026」に、オンライン展示スポンサーとして参加しました。',
  '主催：PMI日本支部　会場：秋葉原会場／オンライン',
  'pmi-forum-2026-kv.png', 'https://pmi-japan.eventos.tokyo/web/portal/426/event/15601', '公式サイトを見る') +
 news_card('2026.02.27 — 02.28', 'Exhibition', '「第19回としまMONOづくりメッセ」に出展しました',
  '豊島区主催の地域企業向け展示会にリミーが出展しました。',
  '会場：サンシャインシティ 展示ホールB　主催：豊島区',
  'toshima-messe-2026-kv.jpg', 'https://www.city.toshima.lg.jp/582/machizukuri/sangyo/kigyo/025518.html', '公式ページを見る', img_pos='center 55%') +
 '</div></section>\n')

# ───────────────────────── works
pages['works.html'] = (
 '実績｜リミー（導入実績・テスト導入）',
 'リミーの導入実績。社名は許諾の範囲でイニシャル表記。',
 hero('WORKS', '実績', '社名は許諾の範囲でイニシャル表記としています。登壇・出展の情報は最新情報ページをご覧ください。') + f'''
<section><div class="wrap">
  <div class="grid g2">
    <div class="card"><h3>A社｜サステナビリティ・ESGメディア</h3><p>6因子の状態計測をテスト導入。サステナビリティ・ESG領域の発信を本業とする中で、社内の人的資本マネジメントにも先進的に取り組まれている1社です。</p></div>
    <div class="card"><h3>P社｜経営コンサルティング</h3><p>6因子の状態計測をテスト導入。クライアント企業の組織課題に日々向き合うプロフェッショナルの視点から、実用性をご検証いただいています。</p></div>
  </div>
  <p class="src">他の導入事例も、許諾を得た上で順次公開します。具体的な事例にご関心のある方は<a href="contact.html">お問い合わせフォーム</a>よりご相談ください。</p>
  <div style="margin-top:28px;"><a class="btn btn-primary" href="contact.html#book">30分個別相談を予約する</a></div>
</div></section>
''')

# ───────────────────────── privacy
pages['privacy.html'] = (
 f'プライバシーポリシー｜{COMPANY}',
 f'{COMPANY}のプライバシーポリシー。',
 hero('PRIVACY POLICY', 'プライバシーポリシー', '制定日：2025年1月1日　最終更新日：2026年11月25日') + f'''
<section><div class="narrow legal">
  <h2>1. 事業者</h2><p>{COMPANY}（以下「当社」）　{REP}　{ADDRESS}</p>
  <h2>2. 取得する個人情報</h2><p>当社は、お問い合わせフォームの利用、サービスのお申し込み、および状態計測サービスのご利用にあたり、以下の個人情報を取得する場合があります。</p>
  <ul><li>氏名・会社名・部署名</li><li>メールアドレス</li><li>お問い合わせ・ご相談内容</li><li>状態計測サービスご利用に伴う回答データ（性別・年齢・職種・入社形態・30問への回答）と、生成されたレポート</li><li>管理者・人事担当者の氏名とメールアドレス</li><li>個別コンサルティング「人生100年時代の、事業の続け方」のお申込み・ご利用に伴う情報：氏名（ふりがな）、住所、電話番号、屋号・事業内容、メールアドレス、お申込みのコース、お支払いの状況</li><li>公式LINEアカウント「しのみほ」を通じて取得する情報：LINEの表示名、LINEが発行する利用者の識別子、友だち追加・ブロックの日時、お送りいただいたメッセージ</li><li>面談・ご相談の内容と、それをもとに作成するトリセツ・手順書など</li><li>WHY WE STAY（取材）でご担当いただく方の氏名・会社名・メールアドレス、取材の内容（原稿・写真）</li></ul>
  <h2>3. 利用目的</h2><ul><li>お問い合わせへの回答・ご連絡</li><li>状態計測レポートの生成・配信、管理者へのフィードバック、ダッシュボードの表示、月次レポートの配信</li><li>サービスの提供・運営・改善（個人を特定しない統計的分析）</li><li>サービスに関するご案内・情報提供</li><li>個別コンサルティングの提供（面談の日程調整、トリセツ等の作成と送付、LINEでのご質問への回答）</li><li>料金の請求・決済・返金、領収書の送付</li><li>公式LINEでのご案内の配信（「100」とお送りいただいた方へのご案内を含む）</li><li>WHY WE STAY（取材・記事の掲載）に関するご連絡、取材記事の掲載（ご本人と会社の許可をいただいた範囲に限ります）</li></ul>
  <p><strong>状態計測の回答データは、人事評価・解雇・懲戒の判断には使用しません。</strong></p>
  <h2>4. AI処理と外部サービスへのデータ送信</h2><p>レポートの生成に大規模言語モデル（Anthropic, Inc. の Claude）を利用しています。送信するのは回答スコアと属性（氏名・性別・年齢・職種・入社形態）、会社名・チーム名・上長の氏名で、メールアドレスは送信しません。送信データはモデルの訓練には利用されません。</p><p>個別コンサルティングでは、面談内容の整理や、トリセツ・手順書・トリセツAIの作成に、Anthropic, Inc. の Claude（Claude Code を含む）を利用します。その際、業務に必要な範囲でご相談の内容を送信することがあります。送信データはモデルの訓練に利用しない設定で利用します。</p>
  <h2>5. 保管と安全管理</h2><p>診断画面・管理画面は Cloudflare Pages で配信し、フォーム・集計APIは Cloudflare Workers で処理します。回答データは Cloudflare, Inc. 提供のデータベース（Cloudflare D1）に暗号化して保管し、月次のバックアップを Google LLC 提供の Google Workspace に保管します（保管時AES-256、通信時TLS1.2以上）。アクセス権は当社の運営者に限定します。企業管理画面はパスワード認証、全通信はHTTPSです。保管期間は診断実施日から3年で、ご契約終了後は6か月以内に削除します。診断結果ページは発行から30日で失効します。レポート・通知メールの配信には Resend, Inc. を利用します。Google・Cloudflare・Anthropic・Resend はいずれも米国の事業者です。各社のプライバシーポリシーは次のとおりです：<a href="https://policies.google.com/privacy" target="_blank" rel="noopener">Google</a>／<a href="https://www.cloudflare.com/privacypolicy/" target="_blank" rel="noopener">Cloudflare</a>／<a href="https://www.anthropic.com/legal/privacy" target="_blank" rel="noopener">Anthropic</a>／<a href="https://resend.com/legal/privacy-policy" target="_blank" rel="noopener">Resend</a>。米国の個人情報の保護に関する制度については、<a href="https://www.ppc.go.jp/files/pdf/USA_report.pdf" target="_blank" rel="noopener">個人情報保護委員会の公表資料（米国）</a>をご覧ください。</p><p>状態計測（診断）では、回答をはじめる前の画面で、利用目的・結果を見る人の範囲・上記4社と各社のプライバシーポリシー・米国の制度の情報・本ポリシーを示し、同意いただいた方だけが回答に進めます。同意の日時と、同意いただいた本ポリシーの版を回答と一緒に記録します。</p><p>公式LINEから受け取った情報と個別コンサルティングのお申込みの情報は、Cloudflare Workers 上に保管し、閲覧できるのは当社の運営者のみです（管理画面は合言葉で保護）。保管期間は、ご契約いただいた方は契約終了後6か月以内、お申込みに至らなかった方は最後のやりとりから1年で削除します（法令で保存が必要な取引記録を除きます）。お支払いは Stripe, Inc. の決済サービスで処理し、クレジットカード番号を当社が受け取ったり保持したりすることはありません。</p>
  <h2>6. 第三者への提供</h2><p>ご本人の同意がある場合、法令に基づく場合、人の生命・身体・財産の保護のために必要な場合を除き、第三者に提供しません。販売パートナー（株式会社オルタナ）には回答データを提供しません。決済のために必要な範囲で、Stripe, Inc. にお客さまの情報を提供します。</p>
  <h2>7. 回答データの取り扱い</h2><p>個人の結果は本人と直属の管理者のみが閲覧できます。企業・経営には集計値のみを提供し、回答者5名未満の区分は集計しません。管理者に共有されるのは6因子と継続定着意思のスコアのみで、設問ごとの回答は共有されません。</p>
  <h2>8. 開示・訂正・利用停止・削除</h2><p>ご本人からの請求には、本人確認のうえ、受領から30日以内に対応または進捗をご連絡します。請求は {EMAIL} まで。</p>
  <h2>9. Cookie・アクセス解析</h2><p>当サイトは Google Analytics を使用しています。Cookieにより収集されるデータに個人を特定する情報は含まれません。ブラウザの設定でCookieを無効にできます。</p>
  <h2>10. 本ポリシーの変更</h2><p>必要に応じて本ポリシーを変更することがあります。変更後のポリシーは本ページに掲載した時点で効力を生じます。</p>
  <h2>11. お問い合わせ窓口</h2><p>{COMPANY}　個人情報保護管理者：四戸美穂　{EMAIL}／<a href="contact.html">お問い合わせフォーム</a></p>
</div></section>
''')

# ───────────────────────── terms
pages['terms.html'] = (
 f'利用規約｜{COMPANY}',
 f'{COMPANY}の利用規約。',
 hero('TERMS OF SERVICE', '利用規約', '制定日：2026年6月1日　最終更新日：2026年10月13日') + f'''
<section><div class="narrow legal">
  <h2>第1条（適用範囲）</h2><p>本規約は、{COMPANY}（以下「当社」）が提供する以下のすべてのサービス（以下「本サービス」と総称）のご利用条件を定めるものです。本サービスをご利用いただくすべてのお客様（以下「ユーザー」）に適用されます。</p>
  <ul><li>REME（リミー）：90日ごとの状態計測、レポート配信、ダッシュボード、指標定義書の提供</li><li>人的資本の指標設計・開示記載の支援</li><li>その他、当社が提供する関連サービス</li></ul>
  <p>各サービス固有の条件がある場合は、本規約に加えて個別利用規約・契約書を別途定め、それらは本規約に優先します。</p>
  <h2>第2条（定義）</h2><ul><li>「ユーザー」：本サービスを利用する法人または個人事業主</li><li>「アカウント」：ユーザー識別のために発行される企業コード等</li><li>「申込書」：当社所定の申込フォームにユーザーが入力し送信した内容</li><li>「利用契約」：本規約および申込書（別途個別契約書を締結した場合はそれを含む）から成る契約</li></ul>
  <h2>第3条（サービス内容）</h2><p>本サービスの具体的な内容・機能・提供範囲は、当社が公開するサービスページ・契約書・申込書等に記載のとおりとします。当社は、サービス改善のため事前告知のうえ機能を追加・変更・削除することがあります。</p><p>状態計測の回数は申込書のプランに定める回数（1回、年2回または年4回）とし、当社はその回数に応じた計測期間（各回14日間を標準とします）を設け、計測期間中に限り回答を受け付けます。計測期間外の回答は、入社後はじめて受ける従業員を除き受け付けません。回数を超える計測は、当社所定の料金で追加できます。</p>
  <h2>第4条（利用契約の成立）</h2><ul><li>ユーザーは、当社所定の申込フォームに必要事項を入力し、本規約に同意して送信することにより、利用契約を申し込みます。</li><li>利用契約は、当社が申込内容を確認し、契約成立の通知を電子メールで送信した時点（個別契約書を締結する場合は、双方の署名が完了した時点）で成立します。申込フォームの送信のみでは成立しません。</li><li>当社は、申込内容に虚偽があるとき、第14条（反社会的勢力の排除）に該当するとき、その他当社がサービスの提供を適切に行えないと判断したときは、申込みを承諾しないことがあります。この場合、受領済みの料金があれば全額返金します。</li><li>本規約は、民法第548条の2に定める定型約款です。ユーザーは、申込時に本規約を利用契約の内容とすることに同意したものとします。</li></ul>
  <h2>第5条（料金・支払い）</h2><ul><li>各サービスの料金は、申込書・契約書に記載の金額とします。表示価格は特段の記載がない限り税抜です。</li><li>支払期日は、原則として請求書発行日の属する月の翌月末日とします。</li><li>支払方法は銀行振込、その他当社が指定する方法とし、振込手数料はユーザーの負担とします。</li><li>支払いが遅延した場合、年14.6％の遅延損害金を請求することがあります。</li><li>本契約には、別途定める初期費用（1回のみ）がかかります。</li><li>スターターの料金は、スターター終了後6か月以内に本契約を締結した場合、本契約の初回請求額に充当します。</li><li>月払いの場合、初回は初期費用と初月分を契約成立時に、2か月目以降は毎月1日に前月分を請求します。</li></ul>
  <h2>第6条（契約期間・解約・返金）</h2><ul><li>本契約の契約期間は1年間とし、期間満了の30日前までにいずれからも書面（メール含む）による申出がないときは、同一条件で1年間更新され、以後も同様とします。スターターは単発契約で、本契約締結の義務を負いません。</li><li><strong>初年度</strong>：本契約の初年度は中途解約できません。初年度の途中で利用をやめる場合も、初年度の利用料金の残額をお支払いいただきます（月払いの場合は残りの月数分を一括）。</li><li><strong>2年目以降</strong>：年払いの場合、契約期間満了の30日前までに書面（メール含む）で通知することにより、次の更新をしないことができます（期間の途中での解約はできません）。月払いの場合、解約希望日の30日前までに書面（メール含む）で通知することにより解約でき、解約日の属する月までの料金をお支払いいただきます。</li><li>すでに支払い済みの料金は返金しません。当社の責めに帰すべき事由による解約の場合はこの限りではありません。</li></ul>
  <h2>第7条（ユーザーの責務）</h2><ul><li>提供された資料・ツール・アカウント情報を、契約の目的の範囲内でのみ使用すること</li><li>第三者にアカウント情報を共有・転売しないこと</li><li>本サービスの利用にあたって関連法令を遵守すること</li><li>状態計測の結果を、従業員の人事評価・解雇・懲戒の判断に使用しないこと</li><li>従業員台帳（氏名とメールアドレス）を入退社に応じて最新に保つこと。受験用のリンクは各計測期間の開始時点の台帳に基づき送付し、台帳に無い従業員への送付について当社は責任を負いません</li></ul>
  <h2>第8条（禁止事項）</h2><ul><li>本サービスを違法・公序良俗に反する目的で使用すること</li><li>当社または第三者の知的財産権・プライバシー権・名誉権を侵害すること</li><li>本サービスのリバースエンジニアリング・複製・改変・二次配布</li><li>当社の事前承諾なく本サービスを転売・再提供すること</li><li>当社のシステムに過剰な負荷をかける行為、不正アクセス</li><li>虚偽の情報を登録すること、なりすまし行為</li></ul>
  <p>上記違反があった場合、当社は事前通告なく利用停止・契約解除を行うことができます。</p>
  <h2>第9条（知的財産権）</h2><p>本サービスを構成するソフトウェア・設問・テンプレート・コンテンツ・ロゴ等の知的財産権は、当社または正当な権利者に帰属します。ユーザーが本サービスを利用して得たアウトプット（レポート・KPI数値等）は、ユーザーが自社の経営判断および開示に利用できます。当社は、サービス改善・統計分析の目的で、個人および企業が特定されない形でデータを利用する権利を留保します。</p>
  <h2>第10条（個人情報の取扱い）</h2><p>当社は、ユーザーおよびその従業員の個人情報を<a href="privacy.html">プライバシーポリシー</a>に従って取り扱います。従業員個人の設問ごとの回答を企業担当者に開示することはなく、6因子および継続定着意思のスコアと集計データのみを共有します。</p>
  <h2>第11条（免責事項）</h2><ul><li>当社は、サービスの中断・データ消失・技術的不具合等が一切発生しないことを保証するものではありません。</li><li>本サービスから得られた結果（レポート・KPI数値・提案等）の活用によって生じる経営判断・業績結果・開示内容について、当社は保証を行いません。離職率の改善幅も約束しません。</li><li>当社が責任を負う場合の損害賠償額の上限は、損害発生月の月額料金相当額（単発サービスの場合は支払総額）とします。当社の故意または重過失による損害については、この限りではありません。</li></ul>
  <h2>第12条（サービスの変更・終了）</h2><p>当社は、事業上の理由により本サービスの内容を変更・終了することがあります。サービス終了の場合は、原則として60日前までにユーザーへ通知します。</p>
  <h2>第13条（規約の変更）</h2><p>当社は、民法第548条の4に基づき、ユーザーの一般の利益に適合する場合、または変更が契約の目的に反せず合理的な場合に、本規約を変更することがあります。変更するときは、効力発生日の30日前までに、変更内容と効力発生日を本サイト上への掲載または登録メールアドレスへの通知により周知します。</p>
  <h2>第14条（反社会的勢力の排除）</h2><ul><li>ユーザーおよび当社は、自己またはその役員が、暴力団、暴力団員、暴力団準構成員、暴力団関係企業、総会屋、社会運動等標ぼうゴロ、特殊知能暴力集団その他これらに準ずる者（以下「反社会的勢力」）に該当しないこと、および反社会的勢力と社会的に非難されるべき関係を有しないことを表明し、将来にわたっても該当しないことを確約します。</li><li>ユーザーまたは当社は、相手方が前項に違反した場合、催告なく直ちに利用契約を解除できます。この場合、解除した側は相手方に生じた損害を賠償する責任を負いません。</li></ul>
  <h2>第15条（準拠法・合意管轄）</h2><p>本規約は日本法に準拠します。本規約および本サービスに関して生じた紛争については、東京地方裁判所を第一審の専属的合意管轄裁判所とします。</p>
  <h2>事業者情報</h2>
  <dl><dt>事業者</dt><dd>{COMPANY}</dd><dt>代表者</dt><dd>{REP}</dd><dt>所在地</dt><dd>{ADDRESS}</dd><dt>連絡先</dt><dd>{EMAIL}</dd></dl>
</div></section>
''')

# ───────────────────────── tokushoho
pages['tokushoho.html'] = (
 f'特定商取引法に基づく表記｜{COMPANY}',
 f'{COMPANY}の特定商取引法に基づく表記。',
 hero('LEGAL', '特定商取引法に基づく表記', '最終更新日：2026年9月6日') + f'''
<section><div class="narrow legal">
  <dl>
    <dt>販売事業者</dt><dd>{COMPANY}</dd>
    <dt>代表者</dt><dd>{REP}</dd>
    <dt>所在地</dt><dd>{ADDRESS}</dd>
    <dt>連絡先</dt><dd>{EMAIL}／<a href="contact.html">お問い合わせフォーム</a>（通常2〜3営業日以内にご返答します）</dd>
    <dt>サービス内容</dt><dd>REME（リミー）：全社員を対象とした90日ごとの状態計測、本人・管理者向けレポートの配信、ダッシュボード、指標定義書の提供</dd>
    <dt>販売価格</dt><dd>従業員規模別の定額制。スターター（診断1回＋90日間の改善フォロー＋結果報告会）と本契約（年4回計測）があり、金額は規模に応じて個別にお見積もりします。表示価格は税抜です。</dd>
    <dt>支払方法</dt><dd>銀行振込（詳細はご契約時にご案内します）</dd>
    <dt>支払時期</dt><dd>請求書発行日の属する月の翌月末日まで</dd>
    <dt>サービス提供時期</dt><dd>ご契約後、別途ご案内するスケジュールに従い提供します（最短2週間で開始）</dd>
    <dt>キャンセル</dt><dd>サービス開始前のキャンセルは個別にご相談ください。サービス開始後のキャンセルは利用規約に基づき対応します。</dd>
    <dt>返金</dd><dd>すでに支払い済みの料金の日割返金は行いません。当社の重大な過失による場合はこの限りではありません。</dd>
    <dt>動作環境</dt><dd>インターネット接続環境・最新のWebブラウザ（Chrome・Safari・Firefox・Edge）。スマートフォンでもご利用いただけます。</dd>
  </dl>
</div></section>
''')

# ───────────────────────── 会社のトップ（3つの事業の入口）
pages['index.html'] = (
 '株式会社リミー｜採用しても、辞めない会社へ。',
 '採用しても、辞めない会社へ。株式会社リミーは、全社員を90日ごとに6つの因子で測る人的資本経営ツール リミー（RE:Me）を開発・運営しています。ESG経営支援ツール メイ、人生100年時代の事業の続け方も提供しています。',
 f'''<header class="top-hero">
  <div class="wrap">
    <div class="eyebrow">{COMPANY}</div>
    <h1>人が辞めない。<br>話が進む。<br>事業が続く。</h1>
    <p class="lead">人が辞めて、仕事が止まる。ESGの話が、社内で止まる。社長が休むと、事業が止まる。<br>株式会社リミーは、会社の「止まる」を減らすための道具とコンサルティングを、3つの事業で提供しています。</p>
  </div>
</header>
<section id="business">
  <div class="wrap">
    <div class="eyebrow">Business</div>
    <h2>3つの事業</h2>
    <div class="biz">
      <a class="biz-card reme" href="reme/">
        <span class="for">経営者・人事の方へ</span>
        <span class="name">人的資本経営 リミー</span>
        <span class="copy">採用しても、辞めない会社へ。</span>
        <span class="desc">全社員を90日ごとに6つの因子で測り、辞める予兆と活躍の度合いを、本人・上司・経営者に返します。測った結果は、人的資本の指標としても使えます。</span>
        <span class="note">株式会社オルタナのネットワーク向けには「be-long」の名称で提供しています（販売：株式会社オルタナ／開発・運営：株式会社リミー）。</span>
        <span class="go">人的資本経営 リミーを見る →</span>
      </a>
      <a class="biz-card mei" href="mei/">
        <span class="for">サステナビリティ推進部・ESG担当の方へ</span>
        <span class="name">ESG経営支援ツール メイ</span>
        <span class="copy">ESGの予算を、「来期」から「今期」へ。</span>
        <span class="desc">「まだ先の話だろう」で先送りされてきたESGの話を、役員会と稟議でそのまま使える一言と根拠にして、1枚にまとめます。根拠は法律と国の統計だけです。</span>
        <span class="go">メイを見る →</span>
      </a>
      <a class="biz-card nen" href="shien.html">
        <span class="for">個人事業主・小さな会社の方へ</span>
        <span class="name">個人事業のご支援</span>
        <span class="copy">休んでも止まらない事業に整える。</span>
        <span class="desc">事業の続け方のコンサルティング、顧客管理を勝手に回す仕組み、インスタ投稿の自動化。いまのお困りごとに合わせて選べます。</span>
        <span class="go">ご支援の一覧を見る →</span>
      </a>
    </div>
  </div>
</section>
<section class="soft">
  <div class="wrap">
    <div class="rep-row">
      <img src="assets/portrait_miho.jpg" alt="CEO &amp; Founder 四戸美穂" width="160" height="160">
      <div>
        <div class="eyebrow">Representative</div>
        <h2 class="rep-name"><span class="role">CEO &amp; Founder</span>四戸 美穂</h2>
        <p class="lead" style="margin-bottom:12px;">3つの事業はどれも、代表の四戸が直接お話を伺うところから始まります。</p>
        <a class="btn btn-secondary" href="representative.html">代表あいさつ</a>
        <a class="btn btn-primary" href="contact.html" style="margin-left:8px;">お問い合わせ</a>
      </div>
    </div>
  </div>
</section>
<script>
/* 以前のトップ（定着診断のLP）の見出しへのリンク（remenow.tokyo/#pricing など）は、移転先の /reme/ へ送る */
(function () {{
  var h = location.hash.replace('#', '');
  var old = ['approach','contact','disclosure','factors','faq','how','limit','management','outcomes','pricing','problem','scenes','trust','video','whitepaper'];  // 旧LPの id 一覧
  if (h && old.indexOf(h) !== -1) location.replace('reme/#' + h);
}})();
</script>
''')

# ───────────────────────── 個人事業のご支援（to-C の入口。中の3つのLPを選ぶ）2026-10-13
SHIEN = [
 ('100nen/', '#C4A15A', 'AIと仕組みで、余白をつくるコンサルティング', '人生100年時代の、事業の続け方', '休んでも止まらない事業に整える。',
  '足し算ではなく、引き算で。続けたい事業を、自分が休んでも回る形に、代表の四戸と一緒に整えます。', '事業の続け方を見る →'),
 ('post/', '#FF7A59', 'インスタ＆スレッズ 自動投稿', '止まらない投稿', '話すだけで、あなたの言葉が毎週インスタと Threads に。',
  '月に1回、質問に答えるだけ。あなたの言葉から縦長のカルーセル投稿ができて、決まった日時にインスタと Threads へ出ていきます。', '止まらない投稿を見る →'),
 ('kit/kokuchi/', '#E0A100', '告知文・画像づくり', 'まとめて告知', '告知文・LP・SNS の画像を、1回の入力で全部そろえる。',
  'あなたの AI に貼るだけ。9媒体の告知文と、媒体ごとのサイズの画像を一度に。画像は好きな投稿の雰囲気でも、用意した型からでも。買い切り・何回でも。', 'まとめて告知を見る →'),
 ('kit/line/', '#12A150', 'LINE 自動配信', '止まらない配信', 'LINE の配信、1か月分を1回で。',
  'AI が書いた1か月分の配信文を、スプレッドシートに入れるだけ。書いた日時に自動で届きます。あなたの Google の中で動くので月額なし。買い切り・何回でも。', '止まらない配信を見る →'),
 ('kit/douga/', '#6A4BC4', '自分の声で動画', '止まらない動画', '録音しないのに、自分の声で動画ができる。',
  '台本を AI と作ると、あなたの声のクローンが読み上げ、字幕とスライドつきの動画・サムネ・チャプターまで。あなたのパソコンで動くので月額なし。買い切り・何本でも。', '止まらない動画を見る →'),
 ('kit/kouza/', '#2F5FB3', 'AIで作るUdemy講座', '止まらない講座', '撮らない、編集しない。AIでサクッとUdemy講座。',
  '構成・台本・声・図解アニメの動画から、Udemy に貼る紹介文・コース画像・審査の前の点検まで。あなたは話して、確かめて、OK を出すだけ。あなたのパソコンで動くので月額なし。買い切り・何講座でも。', '止まらない講座を見る →'),
 ('kit/meishi/', '#2F5BB7', '名刺の管理', '撮るだけ名刺帳', '名刺は、撮って LINE に送るだけ。',
  'AI が読み取って名刺帳に入れ、ボタン1つで組む相手・お客さまに振り分け。お礼メールの下書きまで。あなたの Google の中で動くので月額なし。買い切り・何枚でも。', '撮るだけ名刺帳を見る →'),
 ('kit/nyumon/', '#2F5FB3', 'AIエージェントの動画講座', 'AIエージェントの入り口', 'AIエージェントは、会話だけではじめられる。',
  'エンジニアではない私が、毎日の仕事を任せている、その入り口を全部。ChatGPT・Claude で始める、初心者のための生成AI入門。何か・どこで話しかけるか・どう始めるかを、1本5分ほど・全10話の動画で。第1話は無料で見られます。', 'AIエージェントの入り口を見る →'),
 ('kit/prompt/', '#3457C8', 'AIプロンプト集', 'そのまま使えるAIプロンプト', '作業は AI に。お客さまとの時間は、あなたに。',
  'セミナー資料、配信、診断ツール、申込から入金までの仕組み。ご自身の AI に貼れば、同じ種類のものが作れます。芯の20本と全部の2つから選べます。', 'AIプロンプトを見る →'),
 ('cs/', '#2E9E6B', '仕組み', 'めんどくさがり屋さんのCS', '申込から入金、そのあとまで。',
  '契約書、入金チェック、顧客管理、面談の記録まで。勝手に回る仕組みを、あなたの AI に作らせるキットです。', 'めんどくさがり屋さんのCSを見る →'),
]
_cards = ''.join(f"""      <a class="biz-card has-shot" href="{href}" style="border-top-color:{col};">
        <span class="shot"><img src="assets/shien/{href.strip('/').replace('/', '-')}.jpg" alt="{name}のページの最初の画面" width="780" height="585" loading="lazy"></span>
        <span class="for" style="color:{col};">{kind}</span>
        <span class="name">{name}</span>
        <span class="copy">{copy}</span>
        <span class="desc">{desc}</span>
        <span class="go">{go}</span>
      </a>
""" for href, col, kind, name, copy, desc, go in SHIEN)
from build_kits import SET3_SUM as _SET3_SUM  # 止まらない3点セットの「ばらの合計」（実際に売っている値段の合計）
pages['shien.html'] = (
 '個人事業のご支援｜株式会社リミー',
 '個人事業主・小さな会社のためのご支援。事業の続け方のコンサルティング、顧客管理を勝手に回す仕組み、インスタ投稿の自動化、告知文と SNS 画像をそろえるキットから選べます。',
 hero('SUPPORT', '個人事業のご支援', '個人事業主・小さな会社の方へ。いまのお困りごとに合わせて選べます。') + f"""
<section><div class="wrap">
    <p style="margin:0 0 22px;"><a class="btn btn-secondary" href="erabu.html">迷ったら → どれから始める？チャート（悩みに印を付けるだけ）</a></p>
    <div class="biz">
{_cards}    </div>
    <a href="kit/set3/" style="display:block;margin-top:24px;padding:18px 20px;border:2px dashed #1F2A44;border-radius:14px;background:#FFF1CC;color:#1F2A44;text-decoration:none">
      <span style="display:inline-block;background:#1F2A44;color:#FFC93C;font-size:12.5px;font-weight:700;padding:2px 12px;border-radius:999px">まとめて始めたい方へ</span>
      <b style="display:block;font-size:19px;margin-top:8px">止まらない3点セット（投稿・配信・動画）</b>
      <span style="display:block;font-size:15px;line-height:1.8;margin-top:4px">止まらない投稿・止まらない配信・止まらない動画を、まとめて 99,800円（税込・買い切り。ばらで買うと合計 {_SET3_SUM:,}円）。設定が1回で済む分、ばらより安く。おまけ付き。</span>
      <span style="display:block;font-weight:700;margin-top:6px">セットを見る →</span>
    </a>
    <p class="lead" style="margin-top:28px;">どれが合うか迷ったら、当てはまる悩みに印を付けるだけで、向いているものが分かります。</p>
    <a class="btn btn-primary" href="erabu.html">どれから始める？チャート</a>
</div></section>
""")

# ───────────────────────── どれから始める？チャート（/erabu。/shien の9つから、悩みを選んで提案）2026-11-13
#   チラシ（remenow-docs/flyer-shien）の QR の行き先。悩みは複数選べる（社長「悩みに応じて3つ4つ提案してもいい」）。
#   1. 当てはまる悩みに印（いくつでも） 2. 進め方（人と一緒に／自分のペースで） → 合うものを全部、おすすめ順に出す。
#   結果の画像・名前・説明は SHIEN から取る。値段は書かない（LP で見る）。商品を足したら ERABU_W にも悩みを足す
_ERABU_DATA = json.dumps({href: dict(col=col, kind=kind, name=name, copy=copy, desc=desc, go=go,
                                     img='assets/shien/' + href.strip('/').replace('/', '-') + '.jpg')
                          for href, col, kind, name, copy, desc, go in SHIEN}, ensure_ascii=False)
ERABU_W = [  # (悩み, 合うもの)
 ('やることが多すぎて、何をやめて何を残すか決められない', '100nen/'),
 ('自分が休むと、仕事も収入も止まってしまう', '100nen/'),
 ('インスタ・Threads の投稿が止まっている', 'post/'),
 ('公式LINE の配信が続かない', 'kit/line/'),
 ('動画を出したいけど、録音や編集で止まる', 'kit/douga/'),
 ('Udemy で講座を出したいけど、構成・撮影・登録で止まる', 'kit/kouza/'),
 ('イベントや募集の告知を作るのに、1日かかる', 'kit/kokuchi/'),
 ('申込・契約・入金チェック・顧客管理が手作業', 'cs/'),
 ('もらった名刺がたまって、お礼や連絡が遅れる', 'kit/meishi/'),
 ('AIエージェントが気になるけど、何から始めればいいか分からない', 'kit/nyumon/'),
 ('資料・手順書・定型文づくりを、自分で AI に渡したい', 'kit/prompt/'),
]
# 結果のカードの「申し込む」の行き先と値段。api＝申込の口（/info から今の値段と販売中かを読む。値段のずれを防ぐ）、price＝固定の表示
ERABU_BUY = {
 '100nen/': dict(href='100nen/#plans', cta='3つのコースを見る →', price='料金は、無料の「それ、やめてもいいかも？」を探す会でご説明'),
 'post/': dict(href='post/#price', cta='料金と申込 →', price='買い切り 50,000円（税込）／5回払いもOK'),
 'kit/prompt/': dict(href='kit/prompt/#buy', cta='申し込む →', price='芯の20本 33,000円／全部 66,000円（税込）'),
 'cs/': dict(href='cs/#buy', cta='申し込む →', api='cs', unit='〜 自走のキット・買い切り（税込）'),
 'kit/kokuchi/': dict(href='kit/kokuchi/#buy', cta='申し込む →', api='kokuchi', unit=' 買い切り・何回でも（税込）'),
 'kit/line/': dict(href='kit/line/#buy', cta='申し込む →', api='line', unit=' 買い切り・月額なし（税込）'),
 'kit/douga/': dict(href='kit/douga/#buy', cta='申し込む →', api='douga', unit=' 買い切り・何本でも（税込）'),
 'kit/kouza/': dict(href='kit/kouza/#buy', cta='申し込む →', api='kouza', unit=' 買い切り・何講座でも（税込）'),
 'kit/meishi/': dict(href='kit/meishi/#buy', cta='申し込む →', api='meishi', unit=' 買い切り（税込）', soon='近日発売。ページで中身を先にご覧いただけます'),
 'kit/nyumon/': dict(href='kit/nyumon/', cta='第1話を無料で見る →', api='nyumon', unit=' 買い切り（税込）', soon='12/11 発売。第1話は無料で見られます'),
}
_hrefs = {h for h, *_ in SHIEN}
assert all(h in _hrefs for _, h in ERABU_W), 'ERABU_W の行き先が SHIEN に無い'
assert set(ERABU_BUY) == _hrefs, 'ERABU_BUY と SHIEN の商品が合っていない'
_ERABU_CSS = """
/* 個人事業のご支援の見た目（キットの LP と同じ：丸ゴシック・クリーム地・太い黒枠と影）2026-11-13 社長「リミーのデザインになっているので個人支援のデザインに」 */
:root{--cream:#FFF8E7;--cream-2:#FFF1CC;--yellow:#FFC93C;--coral:#FF7A59;--ink:#1F2A44;--ink-soft:#4A5470;--line:#F0DFAF}
*,*::before,*::after{box-sizing:border-box}
html{-webkit-text-size-adjust:100%;overflow-x:clip}
body{margin:0;background:var(--cream);color:var(--ink);font-family:"Zen Maru Gothic","Hiragino Maru Gothic ProN","Hiragino Sans",sans-serif;font-weight:500;font-size:16px;line-height:1.8;letter-spacing:.02em;-webkit-font-smoothing:antialiased;font-feature-settings:"palt" 1}
h1,h2,p{margin:0}a{color:inherit}
.wrap{max-width:720px;margin:0 auto;padding-inline:20px}
.topbar{background:var(--ink);color:#fff;font-size:12.5px;font-weight:700}
.topbar .wrap{display:flex;justify-content:space-between;align-items:center;height:40px;gap:12px}
.topbar a{color:#fff;text-decoration:none;white-space:nowrap}.topbar a.r{color:var(--yellow)}
.mk{background:linear-gradient(transparent 58%,var(--yellow) 58%,var(--yellow) 92%,transparent 92%);padding:0 .1em}
.hero{padding-block:36px 26px;position:relative;overflow:hidden}
.hero::after{content:"";position:absolute;right:-90px;top:-90px;width:260px;height:260px;border-radius:50%;background:var(--yellow);opacity:.55;z-index:0}
.hero .wrap{position:relative;z-index:1}
.badge{display:inline-flex;align-items:center;gap:8px;background:#fff;border:2px solid var(--ink);border-radius:999px;padding:6px 16px 6px 8px;font-weight:900;font-size:14px;box-shadow:3px 3px 0 var(--ink)}
.badge i{width:26px;height:26px;border-radius:50%;background:var(--yellow);display:inline-grid;place-items:center;font-style:normal;font-size:14px}
.hero h1{font-weight:900;font-size:44px;line-height:1.3;margin-top:20px}
.hero .sub{font-size:17px;line-height:1.85;margin-top:14px;font-weight:700}
@media (max-width:600px){.hero h1{font-size:36px}.hero .sub{font-size:15.5px}}
main{padding-bottom:56px}
.chart{max-width:720px;margin:0 auto;scroll-margin-top:16px}
.q{background:#fff;border:3px solid var(--ink);border-radius:22px;padding:22px 20px;box-shadow:5px 5px 0 var(--ink)}
.q .step{display:inline-block;background:var(--ink);color:var(--yellow);font-weight:900;font-size:12.5px;padding:3px 12px;border-radius:999px;transform:rotate(-2deg)}
.q h2{font-size:23px;font-weight:900;line-height:1.5;margin:12px 0 4px}
.q .hint{font-size:14px;color:var(--ink-soft);margin-bottom:14px}
.q .opts{display:grid;gap:10px}
.q label.opt{display:flex;gap:12px;align-items:flex-start;cursor:pointer;border:2px solid var(--ink);border-radius:14px;padding:12px 14px;font-size:15.5px;font-weight:700;line-height:1.55;background:#fff;transition:background .15s}
.q label.opt:hover{background:var(--cream)}
.q label.opt:has(input:checked){background:var(--cream-2);box-shadow:3px 3px 0 var(--ink)}
.q label.opt input{width:21px;height:21px;margin-top:2px;flex:none;accent-color:var(--coral)}
.q label.opt small{display:block;font-size:13px;font-weight:500;color:var(--ink-soft);margin-top:2px}
.q .next{margin-top:18px;display:flex;flex-wrap:wrap;gap:12px;align-items:center}
.btn{display:inline-flex;align-items:center;justify-content:center;gap:8px;padding:14px 26px;background:var(--coral);color:#fff;font:inherit;font-weight:900;font-size:16px;border:3px solid var(--ink);border-radius:999px;box-shadow:4px 4px 0 var(--ink);cursor:pointer;text-decoration:none}
.btn:active{transform:translate(2px,2px);box-shadow:2px 2px 0 var(--ink)}
.btn.sub{background:#fff;color:var(--ink)}.btn.line{background:#06C755}
.q .err{font-size:14px;color:#C2410C;font-weight:700}
.back{all:unset;cursor:pointer;font-size:14px;color:var(--ink-soft);text-decoration:underline}
.res .lead2{font-size:24px;font-weight:900;line-height:1.5}
.res .lead3{font-size:15px;color:var(--ink-soft);margin:6px 0 18px}
.picks{display:grid;gap:18px}
.pick{display:block;text-decoration:none;color:var(--ink);background:#fff;border:3px solid var(--ink);border-radius:22px;overflow:hidden;position:relative;box-shadow:5px 5px 0 var(--ink)}
.pick img{display:block;width:100%;aspect-ratio:16/9;object-fit:cover;object-position:top;border-bottom:3px solid var(--ink)}
.pick .first{position:absolute;top:12px;left:12px;background:var(--ink);color:var(--yellow);font-size:13px;font-weight:900;padding:4px 14px;border-radius:999px;transform:rotate(-2deg)}
.pick:first-child .first{background:var(--coral);color:#fff;border:2px solid var(--ink);font-size:14px}
.pick .tx{padding:16px 18px 18px;display:flex;flex-direction:column;gap:4px}
.pick .why{font-size:12.5px;font-weight:700;color:var(--ink-soft);background:var(--cream);border-radius:8px;padding:4px 10px;align-self:flex-start}
.pick .k{font-size:13px;font-weight:900;margin-top:4px}.pick .n{font-size:22px;font-weight:900;line-height:1.35}
.pick .c{font-size:15px;font-weight:700;line-height:1.6}.pick .d{font-size:14px;color:var(--ink-soft);line-height:1.8}
.pick .im{display:block}
.pick .pr{margin-top:8px;font-size:16px;font-weight:900;min-height:1.6em}
.pick .acts{display:flex;flex-wrap:wrap;gap:12px;align-items:center;margin-top:10px}
.pick .acts .btn{padding:12px 22px;font-size:15px}
.pick .more{font-size:14px;font-weight:700;color:var(--ink-soft)}
@media (min-width:720px){.picks.many{grid-template-columns:1fr 1fr}.picks.many .pick:first-child{grid-column:1/-1}}
.setbox{margin-top:26px;background:var(--cream-2);border:3px dashed var(--ink);border-radius:22px;padding:20px 18px;position:relative}
.setbox .first{position:static;display:inline-block;background:var(--ink);color:var(--yellow);font-size:13px;font-weight:900;padding:4px 14px;border-radius:999px;transform:rotate(-2deg)}
.setbox .n{font-size:21px;font-weight:900;line-height:1.4;margin-top:10px}.setbox .c{font-size:15px;font-weight:700;line-height:1.7;margin-top:4px}
.setbox .pr{margin-top:8px;font-size:17px;font-weight:900}.setbox .acts{display:flex;flex-wrap:wrap;gap:12px;align-items:center;margin-top:12px}
.setbox .more{font-size:14px;font-weight:700;color:var(--ink-soft)}
.row2{display:flex;flex-wrap:wrap;gap:12px;margin-top:26px}
footer{padding:30px 0 40px;font-size:13.5px;color:var(--ink-soft);text-align:center}
footer a{margin:0 8px}
"""
_ERABU_JS = """
(function(){
var D = __D__, W = __W__, B = __B__, SET = __S__, LINE = 'https://lin.ee/qdIdyeF', API = 'https://shinomiho-line.remeops.workers.dev/kit/';
var el = document.getElementById('chart'), picked = [];
function esc(t){ var d=document.createElement('div'); d.textContent=t; return d.innerHTML; }
function step1(){
  el.innerHTML='<div class="q"><div class="step">質問 1／2</div><h2>当てはまるものに、いくつでも印を付けてください。</h2><p class="hint">いま困っていること・やりたいことを選びます。</p><div class="opts">'+
    W.map(function(w,i){ return '<label class="opt"><input type="checkbox" value="'+i+'"'+(picked.indexOf(i)>=0?' checked':'')+'><span>'+esc(w[0])+'</span></label>'; }).join('')+
    '</div><div class="next"><button class="btn" id="go1">次へ →</button><span class="err" id="er"></span></div></div>';
  document.getElementById('go1').onclick=function(){
    picked=[].map.call(el.querySelectorAll('input:checked'),function(c){return +c.value;});
    if(!picked.length){ document.getElementById('er').textContent='1つ以上選んでください'; return; }
    step2();
  };
}
function step2(){
  el.innerHTML='<div class="q"><div class="step">質問 2／2</div><h2>進め方は、どちらが合いますか？</h2><p class="hint">どちらでも大丈夫です。おすすめの順番が変わります。</p><div class="opts">'+
    '<label class="opt"><input type="radio" name="way" value="hito"><span>人と話しながら、一緒に決めたい<small>代表の四戸が伴走するコンサルティングを先にご案内します</small></span></label>'+
    '<label class="opt"><input type="radio" name="way" value="self"><span>自分のペースで、AI と進めたい<small>買い切りのキットを先にご案内します</small></span></label>'+
    '</div><div class="next"><button class="btn" id="go2">結果を見る →</button><button class="back" id="bk">← ひとつ前に戻る</button><span class="err" id="er"></span></div></div>';
  document.getElementById('bk').onclick=step1;
  document.getElementById('go2').onclick=function(){
    var w=el.querySelector('input[name=way]:checked');
    if(!w){ document.getElementById('er').textContent='どちらかを選んでください'; return; }
    result(w.value);
  };
  el.scrollIntoView({block:'start'});
}
// 止まらない3点セット（2026-11-13）：投稿・配信・動画のうち2つ以上がおすすめに入ったら、まとめ買いの枠を出す
function setBox(order){
  var inSet=SET.parts.filter(function(h){ return order.indexOf(h)>=0; });
  if(inSet.length<2) return '';
  return '<div class="setbox"><span class="first">まとめて始めたい方へ</span><p class="n">止まらない3点セット（投稿・配信・動画）</p><p class="c">'+(inSet.length===3?'おすすめに入った3つを、まとめて。':'おすすめに入った「'+inSet.map(function(h){return esc(D[h].name);}).join('」「')+'」に、「'+esc(D[SET.parts.filter(function(h){return inSet.indexOf(h)<0;})[0]].name)+'」を足した3つを、まとめて。')+'設定が1回で済む分、ばらで買うより安くなります。おまけは「1本のネタから、投稿・配信・動画を全部出す」手順。</p><p class="pr" data-api="set3" data-unit="（税込・買い切り。ばらで買うと合計 '+SET.sum.toLocaleString('ja-JP')+'円）" data-soon="ただいま準備中です"></p><div class="acts"><a class="btn" href="kit/set3/#buy">セットで申し込む →</a><a class="more" href="kit/set3/">セットの中身を見る</a></div></div>';
}
function result(way){
  var hit={}, why={}, order=[];
  picked.forEach(function(i){ var h=W[i][1]; if(!(h in hit)){hit[h]=0; why[h]=[]; order.push(h);} hit[h]++; why[h].push(W[i][0]); });
  if(way==='hito' && !('100nen/' in hit)){ hit['100nen/']=0; why['100nen/']=['人と一緒に決めたい']; order.push('100nen/'); }
  var pr=function(h){ return h==='100nen/' ? (way==='hito'?-10:5) : 0; };
  order.sort(function(a,b){ return (pr(a)-pr(b)) || (hit[b]-hit[a]); });
  var n=order.length;
  el.innerHTML='<div class="res"><p class="lead2">あなたに向いているのは、'+(n>1?'この '+n+' つです。':'これです。')+'</p><p class="lead3">'+(n>1?'上から、おすすめの順です。全部を一度に始めなくて大丈夫。まずは、いちばんのおすすめ1つから。':'ページで中身と値段をご確認ください。')+'</p><div class="picks'+(n>2?' many':'')+'">'+
    order.map(function(h,i){ var x=D[h], b=B[h]; return '<div class="pick" style="border-top-color:'+x.col+'">'+(n>1?'<span class="first">'+(i===0?'いちばんのおすすめ':(i+1)+'番目のおすすめ')+'</span>':'')+'<a class="im" href="'+h+'"><img src="'+x.img+'" alt="'+esc(x.name)+'のページの最初の画面"></a><div class="tx"><span class="why">選んだこと：'+why[h].map(esc).join('／')+'</span><span class="k" style="color:'+x.col+'">'+esc(x.kind)+'</span><span class="n">'+esc(x.name)+'</span><span class="c">'+esc(x.copy)+'</span>'+(i===0?'<span class="d">'+esc(x.desc)+'</span>':'')+'<span class="pr" data-api="'+(b.api||'')+'" data-unit="'+esc(b.unit||'')+'" data-soon="'+esc(b.soon||'')+'">'+esc(b.price||'')+'</span><div class="acts"><a class="btn'+(i===0?'':' sub')+'" href="'+b.href+'">'+esc(b.cta)+'</a><a class="more" href="'+h+'">くわしく見る</a></div></div></div>'; }).join('')+
    '</div>'+setBox(order)+'<div class="row2"><button class="btn sub" id="again">選び直す</button><a class="btn sub" href="shien.html">9つ全部を見る</a><a class="btn line" href="'+LINE+'" target="_blank" rel="noopener">迷ったら公式LINEで相談</a></div></div>';
  document.getElementById('again').onclick=function(){ step1(); el.scrollIntoView({block:'start'}); };
  el.querySelectorAll('.pr[data-api]').forEach(function(p){ var k=p.dataset.api; if(!k) return;
    fetch(API+k+'/info').then(function(r){return r.json();}).then(function(d){
      if(d.open && d.amount){ p.textContent=d.amount.toLocaleString('ja-JP')+'円'+p.dataset.unit; }
      else { p.textContent=p.dataset.soon||'ただいま準備中です'; var bt=p.parentNode.querySelector('.btn'); if(bt && !/無料/.test(bt.textContent)) bt.textContent='くわしく見る →'; }
    }).catch(function(){ p.textContent=''; }); });
  el.scrollIntoView({behavior:'smooth',block:'start'});
}
step1();
})();
""".replace('__D__', _ERABU_DATA).replace('__W__', json.dumps(ERABU_W, ensure_ascii=False)).replace('__B__', json.dumps(ERABU_BUY, ensure_ascii=False)).replace('__S__', json.dumps(dict(parts=['post/', 'kit/line/', 'kit/douga/'], sum=_SET3_SUM)))
_ERABU_TITLE = 'どれから始める？チャート｜個人事業のご支援｜株式会社リミー'
_ERABU_DESC = '個人事業のご支援が多くて迷ったら。当てはまる悩みに印を付けるだけで、いまのあなたに向いているものが分かります。'
#   リミー本体（会社サイト）の head・NAV・FOOTER は使わず、個人向けの見た目の単独ページとして書く（下の __main__ で書き出す）
ERABU_HTML = f'''<!DOCTYPE html>
<html lang="ja">
<head>
{GA}
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{_ERABU_TITLE}</title>
<meta name="description" content="{_ERABU_DESC}">
<link rel="canonical" href="{canon('erabu.html')}">
<meta property="og:type" content="website"><meta property="og:url" content="{canon('erabu.html')}">
<meta property="og:title" content="{_ERABU_TITLE}"><meta property="og:description" content="{_ERABU_DESC}">
<meta property="og:image" content="https://remenow.tokyo/ogp.jpg"><meta property="og:locale" content="ja_JP"><meta name="twitter:card" content="summary_large_image">
<link rel="icon" type="image/png" href="favicon.png">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Zen+Maru+Gothic:wght@500;700;900&display=swap" rel="stylesheet">
<style>{_ERABU_CSS}</style>
</head>
<body>
<div class="topbar"><div class="wrap"><a href="./">株式会社リミー</a><a class="r" href="shien.html">個人事業のご支援 →</a></div></div>
<section class="hero"><div class="wrap">
  <span class="badge"><i>★</i>個人事業のご支援</span>
  <h1>どれから<br><span class="mk">始める？</span></h1>
  <p class="sub">迷ったら、当てはまる悩みに印を付けるだけ。<br>いまのあなたに向いているものを、おすすめの順にご案内します。</p>
</div></section>
<main><div class="wrap"><div class="chart" id="chart" aria-live="polite"></div>
<noscript><p>この画面は JavaScript を使います。<a href="shien.html">ご支援の一覧</a>からお選びください。</p></noscript>
</div></main>
<footer><div class="wrap"><p>© <a href="./">株式会社リミー</a></p><p><a href="shien.html">個人事業のご支援</a><a href="privacy.html">プライバシーポリシー</a><a href="contact.html">お問い合わせ</a></p></div></footer>
<script>{_ERABU_JS}</script>
<script src="/kit/ref.js" defer></script>
</body>
</html>
'''

if __name__ == '__main__':
    for fname, (title, desc, body) in pages.items():
        extra = ('\n' + ldjson(ORG, PERSON, WEBSITE)) if fname == 'index.html' else ''
        html = head(title, desc, '' if fname == 'index.html' else fname, extra) + NAV + body + FOOTER
        with open(os.path.join(ROOT, fname), 'w', encoding='utf-8') as f:
            f.write(html)
        print('wrote', fname, len(html))
    with open(os.path.join(ROOT, 'erabu.html'), 'w', encoding='utf-8') as f:
        f.write(ERABU_HTML)
    print('wrote erabu.html', len(ERABU_HTML))
