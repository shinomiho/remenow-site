# -*- coding: utf-8 -*-
"""リミーの「外国人社員がいる会社へ」LP（reme/gaikoku/index.html）を作る。2026-12-03 社長「話すのに LP が必要」。
軸（社長 12/3）：外国人も含めて、会社全体で人的資本経営を見える化し、企業価値を上げる。外国人だけの別商品にしない。
      ただし「外国人だけで状態を見たいときもある。最終目標は全員で」（社長 12/3）→ 外国人社員だけで始めてよい、と書く。
      全員で使ったときに外国人だけを取り出して見る区分（国籍の属性）はリミーにまだ無い（attr-aggregate.js の軸は部門・年代・性別・職種・入社形態）→ 準備中と書いてある。
作り方：build_index.py が作った reme/index.html の head・CSS・切り替えバー・最終CTA（30分の無料相談）・フッターをそのまま使い、
        メニューと本文（01〜13）だけを差し替える。見た目と予約の入口は /reme/ と同じになる。
実行：python3 _build/build_index.py（最後にこれも呼ぶ）。単独なら python3 _build/build_reme_gaikoku.py（reme/index.html を先に作っておく）
検討メモ：~/remenow-docs/unyou/21_経営企画と事業戦略/検討_リミー×外国人材.md
注意：回答画面の多言語化は準備中（12/3 時点）。ページに「いまは日本語」と書いてある。対応したらここを直す。
"""
import os, re
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

TITLE = 'リミー（RE:Me）｜外国人社員がいる会社の、人的資本経営'
DESC = '日本人も、外国人も、同じ物差しで。リミー（RE:Me）は、外国人社員を含む社員全員の状態を90日ごとに測り、会社全体の人的資本を企業価値につなげる Webツールです。社員300名以下の会社向け。30分の無料相談（オンライン）を受け付けています。'
URL = 'https://remenow.tokyo/reme/gaikoku/'

NAV = '''<nav>
  <div class="wrap">
    <a href="../index.html" class="logo"><img src="../assets/logo_reme.png" alt="リミー（RE:Me）"></a>
    <ul>
      <li><a href="#for">お悩み</a></li>
      <li><a href="#how">しくみ</a></li>
      <li><a href="#after">続けた先</a></li>
      <li><a href="#trust">守り方</a></li>
      <li><a href="../reme/#price">料金</a></li>
      <li class="li-pro"><a href="#supporters" class="nav-pro" title="外国人材の採用・受け入れを支援している方へ">支援する方へ</a></li>
      <li><a href="#contact" class="btn btn-primary">無料相談を予約</a></li>
    </ul>
  </div>
</nav>
'''

BODY = '''<!-- 01 ファーストビュー（外国人社員がいる会社へ） -->
<header class="hero">
  <div class="wrap">
    <div>
      <span class="tagline">外国人社員がいる会社へ</span>
      <h1><span class="nb">日本人も、外国人も。</span><br><em><span class="nb">同じ物差しで、</span><span class="nb">企業価値に。</span></em></h1>
      <p class="sub">言葉の壁で見えにくい一人ひとりの状態を、日本人と同じ30問・同じ90日で測り、会社全体の人的資本として見えるようにします。</p>
      <p class="sub2">まずは外国人社員だけで、状態を見ることから始められます。目指すのは、日本人も含めた全員で人的資本経営を回し続ける会社です。</p>
      <div class="stats">
        <div style="--c:var(--navy)"><b>30<small>問</small></b><span>全員が同じ設問</span></div>
        <div style="--c:#3E3E80"><b>90<small>日</small></b><span>ごとに測る</span></div>
        <div style="--c:var(--accent)"><b>全員<small>へ</small></b><span>外国人から始めてもいい</span></div>
      </div>
      <div class="actions">
        <a href="#contact" class="btn btn-primary">30分の無料相談を予約する</a>
        <a href="#how" class="btn btn-secondary">しくみを見る</a>
      </div>
      <p class="fork"><a href="#supporters"><span class="nb">外国人材の採用・受け入れを</span><span class="nb">支援している方へ&nbsp;→</span></a></p>
    </div>
  </div>
</header>

<!-- 02 こんな悩みに -->
<section id="for">
  <div class="wrap">
    <div class="eyebrow">For you</div>
    <h2>こんな悩みに</h2>
    <p>外国人社員と一緒に働いている、社員300名以下の会社の経営者・人事の方から伺っているお悩みです。</p>
    <div class="pairs">
      <div class="pair"><div class="w"><div><h3>不満が言葉にならないまま、ある日いなくなる</h3><p>言葉の壁があると、困りごとは表に出ません。気づいたときには、もう決めている。</p></div></div><div class="ar" aria-hidden="true">➜</div><div class="s"><div><h3>90日ごとに、本人の状態を聞く</h3><p>話しかけられるのを待たずに、全員に同じ30問で聞きます。前回と比べて、変わった人に早く気づけます。</p></div></div></div>
      <div class="pair"><div class="w"><div><h3>面談はしているのに、本音が分からない</h3><p>通訳越しや遠慮で、「大丈夫です」で終わってしまう。</p></div></div><div class="ar" aria-hidden="true">➜</div><div class="s"><div><h3>言葉より、変化で見る</h3><p>一度の答えではなく、前回の自分との差を見ます。面談で何を聞けばいいかも、レポートに出ます。</p></div></div></div>
      <div class="pair"><div class="w"><div><h3>外国人と日本人で、見方がばらばら</h3><p>外国人社員のことは受け入れの担当者だけが知っていて、会社全体の話にならない。</p></div></div><div class="ar" aria-hidden="true">➜</div><div class="s"><div><h3>全員を、同じ物差しで見る</h3><p>日本人も外国人も同じ設問なので、どの部署も同じ画面で比べられます。会社全体の人的資本として、経営会議で話せます。</p></div></div></div>
      <div class="pair"><div class="w"><div><h3>これから、職場を選ばれる側になる</h3><p>制度が変わり、働く人が職場を移りやすくなる。採っても、残ってもらえるかが分からない。</p></div></div><div class="ar" aria-hidden="true">➜</div><div class="s"><div><h3>「残りたい職場か」を、数字で確かめる</h3><p>6つの因子と「ここで続けたい」気持ちを、90日ごとに確かめます。手を打ったら、次の回で効いたかが分かります。</p></div></div></div>
    </div>

    <div class="market">
      <div class="bigstat"><div class="n">257<small>万人</small></div><div><p style="margin:0">日本で働く外国人の数です（2025年10月末）。届け出が義務になってから最も多く、外国人を雇う事業所も37万か所を超えました。外国人社員がいることは、もう一部の会社の話ではありません。</p><p class="src" style="margin:6px 0 0">出典：厚生労働省「『外国人雇用状況』の届出状況まとめ（令和7年10月末時点）」</p></div></div>
      <div class="bigstat"><div class="n">2027<small>年</small></div><div><p style="margin:0">技能実習に代わる「育成就労」が始まる年です（4月から）。一定の条件のもとで、本人の意思で職場を移れるようになります。採ることと同じくらい、残りたいと思える職場であることが問われます。</p><p class="src" style="margin:6px 0 0">出典：出入国在留管理庁「育成就労制度」</p></div></div>
    </div>
  </div>
</section>

<!-- 03 しくみ -->
<section id="how" class="soft">
  <div class="wrap">
    <div class="eyebrow">How it works</div>
    <h2>外国人社員も含めて、会社全体で回す仕組み</h2>
    <p class="motto"><span>測るのは、リミー。</span><span>動くのは、会社。</span><span>支えるのは、専門家。</span></p>
    <div class="roles">
      <div class="card"><span class="who">リミーがやること</span><h3>全員を90日ごとに測って、見えるようにする</h3><p>日本人も外国人も同じ30問で測り、前回からの変化と、次に話すべきことを本人・上司・会社に届けます。</p></div>
      <div class="card"><span class="who">会社がやること</span><h3>結果をもとに、本人と話して動く</h3><p>上司が本人と話し、この90日で何を変えるかを決めて動きます。次の回で、その一手の変化を確かめます。</p></div>
      <div class="card"><span class="who">支える人</span><h3>外国人材の受け入れを支える専門家と一緒に</h3><p>登録支援機関や採用の担当の方など、外国人社員を支えている方と一緒に使えます。結果をもとに、面談や生活の支えにつなげます。</p></div>
    </div>

    <div class="outs">
      <div class="out"><div class="ph"><img src="../reme/sample/img/report.jpg" alt="本人に届く診断レポートの画面" loading="lazy"></div><div class="bd"><span class="to">本人に</span><p>自分の状態がわかるフィードバック。強みと伸ばすポイント、次の一歩のヒント。上司に話す前に、自分で振り返れます。</p></div></div>
      <div class="out"><div class="ph"><img src="../reme/sample/img/mail_manager.jpg" alt="上司に届くマネジメントレポートの画面" loading="lazy"></div><div class="bd"><span class="to">上司に</span><p>部下ごとの変化と、面談で使える声かけ。下がった人に早めに気づき、何を話せばいいかが分かります。</p></div></div>
      <div class="out"><div class="ph"><img src="../reme/sample/img/dashboard.jpg" alt="経営・人事が見るダッシュボードの画面" loading="lazy"></div><div class="bd"><span class="to">経営・人事に</span><p>部署ごとの状態と、前回からの変化。外国人社員の多い部署も、そうでない部署も、同じ画面で比べられます。</p></div></div>
    </div>
    <p class="note" style="margin-top:10px">画面は見本です（人名・数字は架空）。<a href="../reme/sample/">サンプルレポートを見る →</a></p>

    <h3 style="margin:28px 0 10px">始め方は、外国人社員だけからでも</h3>
    <div class="roles">
      <div class="card"><span class="who">はじめ</span><h3>外国人社員だけで始める</h3><p>いちばん気になっている人たちの状態から見ます。受け入れの部署や支援機関の方と一緒に、小さく始められます。</p></div>
      <div class="card"><span class="who">つぎ</span><h3>同じ職場の日本人社員にも広げる</h3><p>同じ30問なので、あとから加わっても比べられます。「外国人の問題」ではなく「職場の状態」として話せるようになります。</p></div>
      <div class="card"><span class="who">ゴール</span><h3>全員で、会社全体の人的資本経営に</h3><p>日本人も外国人も同じ物差しで90日ごとに見て、経営会議で企業価値の話としてあつかいます。</p></div>
    </div>
    <p class="note" style="margin-top:10px">全員で使いながら、外国人社員だけを取り出して見る区分は準備中です（いまは部署・年代・職種・入社の形で分けて見られます）。どの分け方でも、答えた人が5名未満のまとまりは、本人が分からないように数字を出しません。</p>

    <div class="card" style="padding:18px 22px;margin-top:22px;border-left:6px solid var(--accent)">
      <h3 style="margin:0 0 4px">回答の言語について</h3>
      <p style="margin:0">いまの回答画面は日本語です。外国人社員が母語で答えられるよう、ベトナム語とやさしい日本語から準備を進めています。対応の時期と、御社で必要な言語は、無料相談でお聞きします。</p>
    </div>
    <p class="note" style="margin-top:12px">いまの評価制度や面談の仕組みは変えません。人事の手作業は、招待メールを送ることだけです。設問と6つの因子の詳しい説明は <a href="../reme/#factors">リミーの紹介ページ</a> にあります。</p>
  </div>
</section>

<!-- 04 続けた先に -->
<section id="after">
  <div class="wrap">
    <div class="eyebrow">What changes</div>
    <h2>採用しても、辞めない会社へ。</h2>
    <p>外国人社員も含めて、90日ごとのひとまわりを続けた先で、会社の中に残っていくものです。</p>
    <div class="after">
      <div class="card"><span class="k">定着</span><h3>いなくなる前に、話せている</h3><p>変化が出た人に、申し出の前に気づいて面談できます。採用と渡航・教育にかけた費用が、会社に残ります。</p></div>
      <div class="card"><span class="k">育成</span><h3>上司が、一人ひとりの次の一手を持っている</h3><p>言葉や文化が違っても、本人と決めた一手とその結果が90日ごとに積み上がります。</p></div>
      <div class="card"><span class="k">信頼</span><h3>取引先に、根拠をもって説明できる</h3><p>大企業は、取引先で働く外国人の働き方を確かめるようになっています。全員を同じ物差しで見ていることが、そのまま説明の土台になります。</p></div>
    </div>
    <div class="kouka">
      <p class="kv-h">その先にあるのが、<em>企業価値</em>です。</p>
      <ol class="kv"><li><b>人への投資</b><span>全員を、90日ごとに測る・話す・動く</span></li><li><b>辞めない・育つ</b><span>人数で確かめる</span></li><li><b>利益が残る</b><span>採用費と、育てた時間が残る</span></li><li><b>企業価値が上がる</b><span>選ばれ、続く会社に</span></li></ol>
    </div>
  </div>
</section>

<!-- 05 守り方 -->
<section id="trust" class="soft">
  <div class="wrap narrow">
    <div class="eyebrow">Trust</div>
    <h2>本音で答えられるように、守ります。</h2>
    <p>立場の弱い人ほど、正直に答えると不利になるのではと考えます。だから、答えやすさを先に守ります。</p>
    <div class="card" style="padding:20px 22px"><ul class="plain" style="font-size:15px">
      <li>診断の結果は、評価・解雇・懲戒の判断に使いません</li>
      <li>個人の結果が届くのは、本人と直属の上司。会社の人事担当者も管理画面で見られます。経営への報告は集計値です</li>
      <li>1問ごとの回答は、上司にも人事にも見えません</li>
      <li>5名未満の部署は集計しません</li>
      <li>ご紹介した専門家・販売パートナーは、診断データを受け取りません</li>
    </ul></div>
    <p class="note" style="margin-top:12px">外国人社員に始める前に「答えた内容で契約や更新を決めない」ことを、会社から先に伝えていただくようお願いしています。データの守り方の詳細は <a href="../reme/#trust">リミーの紹介ページ</a> をご覧ください。</p>
  </div>
</section>

<!-- 06 支援する方へ -->
<section id="supporters">
  <div class="wrap narrow">
    <div class="eyebrow">For supporters</div>
    <h2>外国人材の採用・受け入れを支援している方へ</h2>
    <p>登録支援機関、人材紹介、受け入れ後のケアをしている方と、一緒にご案内しています。定期の面談の前に、本人の変化が分かっていれば、話す中身が変わります。</p>
    <div class="roles">
      <div class="card"><h3>面談の前に、変化が分かる</h3><p>90日ごとの結果から、前回より下がった人と、何を聞けばいいかが分かります。</p></div>
      <div class="card"><h3>受け入れ企業と、同じ画面で話せる</h3><p>会社の人事と同じ結果を見ながら、次の一手を一緒に決められます。</p></div>
      <div class="card"><h3>ご紹介・販売パートナーとして</h3><p>担当している受け入れ企業へのご紹介の形は、ご相談のうえで決めます。</p></div>
    </div>
    <p style="margin-top:16px"><a href="#contact" class="btn btn-secondary">支援する方の無料相談を予約する</a></p>
  </div>
</section>

<!-- 07 料金とよくある質問 -->
<section id="faq" class="soft">
  <div class="wrap narrow">
    <div class="eyebrow">FAQ</div>
    <h2>よくあるご質問</h2>
    <details><summary>外国人社員だけで使えますか</summary><p>使えます。まず外国人社員だけで状態を見て、そのあと日本人社員にも広げる始め方をおすすめしています。同じ30問なので、あとから全員で比べられます。なお、答えた人が5名未満のまとまりは、本人が分からないように数字を出しません。</p></details>
    <details><summary>外国語で答えられますか</summary><p>いまの回答画面は日本語です。ベトナム語とやさしい日本語から準備を進めています。必要な言語と時期は、無料相談でお聞きします。</p></details>
    <details><summary>料金はいくらですか</summary><p>リミーと同じ料金（年額・社員数に応じた料金）です。外国人社員がいても、追加の料金はかかりません。<a href="../reme/#price">料金を見る →</a></p></details>
    <details><summary>今お願いしている登録支援機関と一緒に使えますか</summary><p>使えます。支援機関の方と結果を見ながら、面談や受け入れの支えにつなげられます。データをどこまで共有するかは、会社が決めます。</p></details>
    <details><summary>対象はどんな会社ですか</summary><p>外国人社員と一緒に働いている、社員300名以下の会社です。製造・介護・食品・建設・外食など、業種は問いません。</p></details>
  </div>
</section>

'''


COLOR_SWAP = {
    '#7B3F78': '#1F6F6B',  # 差し色（紫 → 青緑）
    '#F3EEF5': '#E6F2F0',  # 差し色のうすい地
    '#F0C8EC': '#A8E3D6',  # ヒーローの強調文字・縁（ピンク → ミント）
    '#5A4A8C': '#2F6F80',  # 図の3段目
    '#C9B6D8': '#B6D8D2',
}


def main():
    src = open(os.path.join(ROOT, 'reme', 'index.html'), encoding='utf-8').read()
    s = src
    # 頭：題名・説明・URL を差し替え、/reme/ 用の構造化データは外す
    s = re.sub(r'<title>.*?</title>', f'<title>{TITLE}</title>', s, count=1)
    s = re.sub(r'(<meta (?:name|property)="(?:description|og:description|twitter:description)" content=")[^"]*"', lambda m: m.group(1) + DESC + '"', s)
    s = re.sub(r'(<meta (?:property|name)="(?:og:title|twitter:title)" content=")[^"]*"', lambda m: m.group(1) + TITLE + '"', s)
    s = s.replace('<link rel="canonical" href="https://remenow.tokyo/reme/">', f'<link rel="canonical" href="{URL}">', 1)
    s = s.replace('<meta property="og:url" content="https://remenow.tokyo/reme/">', f'<meta property="og:url" content="{URL}">', 1)
    s = re.sub(r'(<meta name="keywords" content=")[^"]*"', r'\1リミー,RE:Me,外国人社員,外国人材,定着,人的資本経営,中小企業,育成就労,特定技能,登録支援機関"', s, count=1)
    s = re.sub(r'<script type="application/ld\+json">.*?</script>\n?', '', s, flags=re.S)
    # メニューと本文（01〜13）を差し替える。最終CTA（14）からあとは /reme/ のまま
    s = re.sub(r'<nav>.*?</nav>\n', lambda m: NAV, s, count=1, flags=re.S)
    i, j = s.index('<!-- 01 ファーストビュー'), s.index('<!-- 14 最終CTA')
    s = s[:i] + BODY + s[j:]
    # 1階層深いので、相対パスを ../ → ../../ に（切り替えバー・フッター・画像すべて）
    s = re.sub(r'\b(href|src|poster)="\.\./', r'\1="../../', s)
    s = s.replace("url('../", "url('../../")
    # 色味（社長 12/3「ちょっと変えて」）：紺はリミーのまま、差し色を紫→青緑にしてこのページらしさを出す
    for a, b in COLOR_SWAP.items():
        s = s.replace(a, b)
    out = os.path.join(ROOT, 'reme', 'gaikoku')
    os.makedirs(out, exist_ok=True)
    open(os.path.join(out, 'index.html'), 'w', encoding='utf-8').write(s)
    print('wrote reme/gaikoku/index.html')


if __name__ == '__main__':
    main()
