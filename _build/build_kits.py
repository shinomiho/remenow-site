# -*- coding: utf-8 -*-
"""個人向けメニュー「リミー〇〇」のキットの販売ページ（2026-11-03 社長「LP・申込・Stripe の金額・規約まで全部」）。
   python3 _build/build_kits.py → kit/<key>/index.html（販売ページ）・terms/（規約と特商法）・thanks/（買ったあと）
   買う口は shinomiho-line の /kit/<key>/（line-worker/src/kit.js）。値段はそちらの vars KIT_<KEY>_AMOUNT。空なら「準備中」と出る。
   どのキットも、こちらのサーバーでは何も作らない（お客さまの AI とブラウザで作る）。出力の HTML は直接直さず、ここを直して作り直す。"""
import os, html, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import art_prompt as ART

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
API = 'https://shinomiho-line.remeops.workers.dev/kit'
LINE_URL = 'https://lin.ee/qdIdyeF'
SODAN_KITS = ('kokuchi', 'line', 'douga', 'meishi', 'nyumon', 'set3', 'kouza')  # 公式LINEの相談 bot（line-worker/src/sodan.js）が答えるキット
e = html.escape

KITS = {
 'kokuchi': dict(
  name='まとめて告知',
  kind='告知文・画像づくり',
  title='まとめて告知｜告知文・LP・SNS の画像を、1回の入力で全部そろえる',
  desc='好きな投稿を見せて、その雰囲気で。または用意した型から。Instagram・Threads・X・Facebook・LINE・note・Peatix・stand.fm の告知文と画像を、媒体ごとの形とサイズで。あなたの AI に貼るだけのキット。買い切り・回数無制限。',
  terms_version='2026-11-13',
  h1='告知、<br><span class="mk">1回の入力で</span><br>全部そろう。',
  sub='告知文・LP・SNS の画像を、媒体ごとの形とサイズで。<br>画像は、好きな投稿の雰囲気でも、用意した型からでも。',
  what=['<b>告知の素</b>：AI が1問ずつ聞くので、答えるだけ',
        '<b>告知文</b>：9媒体の長さと口調に、一度に書き分け',
        '<b>画像</b>：好きな投稿を見せて、その雰囲気で／型から選んで。どちらでも全サイズ',
        '<b>LP</b>：申込の手前に置く1ページも、ファイル1枚で'],
  pains=['Peatix 用、インスタ用、note の見出し……サイズが全部ちがう', '同じ告知を、媒体ごとに書き直している', '画像を AI に頼むと、文字が崩れる', 'デザインは、毎回なんとなく'],
  big='告知のたびの「作り直し」を、<br><span class="mk">1回で終わらせる。</span>',
  steps=[('AI に聞かれたことに答える', '指示文を貼ると、AI が1問ずつ聞いてきます。答え終わると、告知の文言がまとまった「告知の素」が1枚できます。'),
         ('告知文を、媒体ごとに', '告知の素を貼ると、Instagram・Threads・X・Facebook・LINE・note・Peatix・stand.fm・メールの形に書き分けて出てきます。'),
         ('画像は、2つのやり方から', '好きな投稿のスクリーンショットを見せると、並べ方・色・文字の強弱を読み取って、あなたの文言で全サイズの画像を組みます（会話で自由に直せます）。人のデザインを参考にしたくないときは、用意した型から選んで、文言を入れるだけでも作れます。'),
         ('PNG で保存して、出すだけ', '画像はその場で正しいサイズの PNG に。投稿・登録は、いつもどおりあなたが行います。')],
  media=[('Instagram', '正方形・縦長・ストーリーズ'), ('Threads', '縦長'), ('X', '投稿の画像'), ('Facebook', '投稿・イベントのカバー'), ('LINE', '配信の画像'),
         ('note', '記事の見出し画像'), ('Peatix', 'イベントのメイン画像'), ('stand.fm', '放送のサムネ'), ('自分で指定', '幅と高さを入れれば、どんな大きさでも')],
  extra_h='参考にしたくない方は、型から。',
  extra='用意した型（並べ方・配色・文字の形）から選んで、文言を入れるだけで全サイズを一度に保存できる「サムネ一式ツール」も付いています。人の投稿を参考にしたくない方、早く作りたい方はこちら。画像は、あなたのブラウザの中だけで作られます（写真もどこにも送られません）。',
  need=['AI のチャット（Claude がいちばん確実です。文章だけなら ChatGPT でも）', 'パソコンかスマホのブラウザ', 'AI の利用料はご自身のご契約です（無料の範囲でも使えますが、画像のデザインまでなら有料プランが安定します）'],
  ok=['セミナー・イベント・講座を、ひとりで告知している', 'いくつもの SNS に、同じ告知を出している', 'デザインの「好き」は分かるけど、作るのは苦手', 'AI のチャットに貼ることに、抵抗がない'],
  ng=['投稿・予約まで、全部自動でやってほしい', '作るのも直すのも、誰かに代わりにやってほしい', 'ロゴや写真を、他人の投稿からそのまま使いたい'],
  price_note='税込・買い切り・何回でも使えます',
  faq=[('何回まで使えますか？', '回数の上限はありません。告知のたびに、何度でもお使いください。'),
       ('ChatGPT でも使えますか？', '告知文は使えます。画像のデザイン（画面を作って保存するところ）は、Claude がいちばん確実です。'),
       ('人の投稿を参考にしても大丈夫ですか？', '参考にするのは、並べ方・色・文字の強弱などの雰囲気だけです。ロゴ・写真・イラスト・文章はそのまま使わないよう、指示文に書いてあります。'),
       ('使い方を質問できますか？', 'つまずいたら、公式LINE「しのみほ」に「相談」と送ってください。止まった画面のスクショを送ると、AI がこのキットの手順書をもとに、次に押す場所をお答えします。AI で解決しないときは、お支払いから30日以内なら、担当の者がトークでお返事します（作成代行・設定代行は付いていません）。'),
       ('返金はできますか？', 'デジタル商品のため、専用リンクをお送りしたあとの返金はできません。')],
  # 規約の第2条・第3条（キットごとの中身）と、特商法の欄
  t_content=['本キットは、告知の文言・告知文・LP・告知画像を、お客さまご自身の AI に作らせるための指示書（ウェブページ）と、お客さまのブラウザの中で画像を作る道具（サムネ一式ツール）です。',
             'お渡しは、お客さま専用のリンク（プロンプトライブラリー）をメールでお送りする方法で行います。',
             '本キットは「作り方」をお渡しするものであり、当社が告知文・画像・LP を作ること、投稿・登録・公開を行うことは含みません。',
             '回数の上限なく、何度でもお使いいただけます。指示書と道具の追加・修正（更新）は、同じリンクでご覧いただけます。'],
  t_need=['告知文や画像を作る AI（Claude・ChatGPT など）のアカウントは、お客さまご自身でご用意・ご契約ください。その利用料は、お客さまのご負担です。',
          '作ったものを投稿・登録・公開する各サービス（SNS・Peatix・ホームページなど）のアカウントと操作は、お客さまご自身で行ってください。',
          '画像のデザインで他の方の投稿を参考にするときは、雰囲気だけを参考にし、ロゴ・写真・イラスト・文章などをそのまま使わないでください。お客さまが用意した写真・文言の権利は、お客さまご自身でご確認ください。'],
  cost=[('AI のチャット（Claude・ChatGPT など）', '0円〜。文章だけなら無料の範囲でも。画像のデザインまで安定して作るなら、Claude の有料プラン（月20ドル・約3,000円＋税）')],
  t_extra_cost='インターネット接続の通信料。AI（Claude・ChatGPT など）の利用料（お客さまのご契約）',
  t_env='最新のWebブラウザ（Chrome・Safari・Firefox・Edge）と、AI のチャット（画像のデザインは Claude を推奨）',
  thanks_first='メールのリンクを開いて、1ページ目「告知の素」から始めてください。',
 ),
 'line': dict(
  name='止まらない配信',
  kind='LINE 自動配信',
  title='止まらない配信｜LINE の配信、1か月分を1回で',
  desc='1か月分の LINE 配信文を AI で作り、スプレッドシートに入れるだけ。書いた日時に、友だち全員へ自動で届きます。あなたの Google の中で動くので、月額はかかりません。買い切り・何回でも。',
  terms_version='2026-11-13',
  theme={'cream': '#EFFAF1', 'cream-2': '#DDF3E3', 'yellow': '#8EDDA8', 'coral': '#12A150', 'line': '#CFE9D6', 'mint': '#12A150', 'ng': '#C0392B'},
  foot_note='LINE は LINEヤフー株式会社の商標または登録商標です。本キットは、LINEヤフー株式会社が提供するものではありません。',
  h1='LINE の配信、<br><span class="mk">1か月分を</span><br>1回で。',
  sub='文章は、あなたの AI が。届けるのは、あなたのスプレッドシートが。<br>書いた日時に、友だち全員へ自動で届きます。',
  visual='''<figure class="flow" aria-label="スプレッドシートに書いた配信が、LINE に届くイメージ">
    <div class="sheet"><div class="cap">スプレッドシートに書くと</div>
      <table><tr><th>配信日</th><th>時刻</th><th>本文</th></tr>
      <tr><td>12/1</td><td>8:00</td><td>おはようございます…</td></tr>
      <tr><td>12/8</td><td>8:00</td><td>今月の予約を…</td></tr>
      <tr><td>12/15</td><td>20:00</td><td>今週のひとこと…</td></tr></table></div>
    <div class="arrow" aria-hidden="true">▼</div>
    <div class="phone"><div class="cap">書いた日時に、LINE へ届く</div>
      <div class="talk"><div class="talk-h">あなたの公式アカウント</div>
        <div class="talk-b"><div class="day">12月1日（火）</div>
          <div class="msg"><i></i><p>おはようございます。<br>忙しい朝こそ、深呼吸をひとつ。<br>今週も、無理なくいきましょう。</p><time>8:00</time></div></div></div></div>
    <figcaption>画面はイメージです。文面は例です。</figcaption>
  </figure>''',
  what=['<b>配信の素</b>：AI が1問ずつ聞くので、答えるだけ',
        '<b>1か月分の配信文</b>：あなたの口調で、案内は4本に1本まで',
        '<b>好きなタイミングで配信</b>：日時も回数も、自分で決められる。週1回でも、毎日でも',
        '<b>自動で配信</b>：パソコンを閉じていても、書いた日時に届く',
        '<b>切らさない</b>：残りが2本になったら、通数が足りなくなりそうなら、メールで知らせる'],
  pains_h='LINE の配信、<br>こうなっていませんか。',
  pains=['友だちはいるのに、配信が止まっている', '毎回「今日は何を書こう」から始まる', '書いても、予約するのを忘れる', '配信ツールの月額が、気になる'],
  big='配信を止めないために、<br><span class="mk">月に1回だけ、座る。</span>',
  steps=[('最初の設定をする', 'スプレッドシートをコピーして、LINE のトークンを貼ります。AI が1つずつ案内するので、画面を見せながら進められます。最初の1回だけです。'),
         ('AI に聞かれたことに答える', '指示文を貼ると、AI が1問ずつ聞いてきます。答え終わると、あなたの話し方と出せる話がまとまった「配信の素」が1枚できます。'),
         ('1か月分を作って、読んで直す', '配信の素を貼ると、1か月分の配信文ができます。読んで直したら、取り込み用の枠をコピーして、スプレッドシートに貼ります。'),
         ('あとは、届く', '書いた日時に、友だち全員へ自動で届きます。残りが2本になると、メールでお知らせします。')],
  media_tag='ついてくるもの',
  media_h='止まらないように、<br>見張りつき。',
  media=[('お試し送信', '行を選んで、自分にだけ送れる'), ('二重に送らない', '届いたか分からない時は、自動で送り直さない'), ('通数の見張り', '今月足りなくなりそうなら、メールで'),
         ('残りの見張り', '残り2本で、次を作る合図'), ('画像', '本文の上に1枚つけられる'), ('止める', 'メニューから、いつでも止められる')],
  extra_h='あなたの Google の中で、動きます。',
  extra='スプレッドシートをコピーして使うので、リミーのサーバーは通りません。トークンも配信文も、あなたの Google の中だけにあります。だから月額がかからず、リミーに何があっても、配信は止まりません。',
  need=['LINE 公式アカウント（お持ちでなければ、無料で作れます）', 'Google アカウント（無料のもので動きます。会社のアカウントは管理者の設定で使えないことがあるので、個人の Gmail で）', 'スマホの LINE（自分の公式アカウントを友だち追加して、届き方を確かめるのに使います）', 'AI のチャット（Claude・ChatGPT など）', 'パソコンと Google Chrome（最初の設定に使います）', 'LINE の通数の料金はご自身のご契約です。無料プランは月200通までで、配信1本につき友だちの人数分を使います（50人に週1回で、ちょうど200通）。お試しの送信も数に入ります'],
  ok=['友だちはいるのに、配信が続かない', 'ひとりで事業をしていて、配信に時間をかけられない', '配信ツールの月額を、増やしたくない', 'AI のチャットに貼るくらいなら、できる'],
  ng=['友だちを分けて、人ごとに配信を変えたい', '登録の順に届けるステップ配信をしたい', '設定も文章も、誰かに代わりにやってほしい'],
  price_note='税込・買い切り・何回でも使えます',
  faq=[('月額はかかりますか？', '本キットの月額はかかりません。LINE 公式アカウントの通数が無料プランの月200通を超えるときは、LINE のプランの料金がかかります（お客さまのご契約です）。'),
       ('いつ、何回配信できますか？', 'ご自身の好きなタイミングで配信できます。日時は1本ずつ決められ、回数にも決まりはありません。自動の確認は15分ごとなので、書いた時刻から15分ほど遅れて届くことがあります。回数を増やすほど、LINE の通数を使います。'),
       ('何人に届きますか？', '友だち全員に届きます。友だちを分けて送る機能はありません。'),
       ('パソコンを閉じていても届きますか？', '届きます。スプレッドシートの仕組みは Google の中で動くので、パソコンの電源は関係ありません。'),
       ('すでに別の配信ツールを使っています。', 'そのツールと同じ LINE 公式アカウントに併用できる場合が多いですが、設定によります。トークンの「再発行」を押すと、そのツールが止まるのでご注意ください。'),
       ('文章は AI 任せで大丈夫ですか？', '配信の前に、あなたが読んで直す手順にしています。体験談や実績は、あなたが話したことだけを使うように指示文で決めています。'),
       ('使い方を質問できますか？', 'つまずいたら、公式LINE「しのみほ」に「相談」と送ってください。止まった画面のスクショを送ると、AI がこのキットの手順書をもとに、次に押す場所をお答えします。AI で解決しないときは、お支払いから30日以内なら、担当の者がトークでお返事します（作成代行・設定代行は付いていません）。'),
       ('返金はできますか？', 'デジタル商品のため、専用リンクをお送りしたあとの返金はできません。')],
  t_content=['本キットは、LINE 公式アカウントの配信文をお客さまご自身の AI に作らせるための指示書（ウェブページ）と、決めた日時に配信する仕組みが入ったスプレッドシート（お客さまの Google アカウントにコピーして使うもの）です。',
             'お渡しは、お客さま専用のリンク（プロンプトライブラリー）をメールでお送りする方法で行います。',
             '本キットは「作り方」と「仕組み」をお渡しするものであり、当社が設定を代行すること、配信文を作ること、配信を行うことは含みません。配信は、お客さまの Google アカウントと LINE 公式アカウントで行われます。当社はトークン・配信文・友だちの情報を受け取りません。',
             '回数の上限なく、何度でもお使いいただけます。指示書の追加・修正（更新）は、同じリンクでご覧いただけます。コピー済みのスプレッドシートは更新されません。新しい版は、同じリンクからコピーし直してお使いいただけます。'],
  t_need=['LINE 公式アカウント、Google アカウント、AI（Claude・ChatGPT など）のアカウントは、お客さまご自身でご用意・ご契約ください。その利用料は、お客さまのご負担です。',
          'LINE 公式アカウントの通数は、お客さまのご契約のプランの範囲で使われます。配信先の友だちの人数によっては、有料プランが必要になります。',
          'トークンは、お客さまご自身で管理してください。AI のチャットや他の人に渡さないでください。',
          '配信の内容は、お客さまの責任で確認し、LINE の利用規約・ガイドラインと法令（特定商取引法・景品表示法・著作権法など）を守ってください。'],
  cost=[('LINE 公式アカウント', '0円（無料プランは月200通まで）。超えると有料プラン（月5,000円＋税〜）'), ('AI のチャット（Claude・ChatGPT など）', '0円〜。無料の範囲でも作れます。たくさん作るなら有料プラン（月20ドル・約3,000円＋税）')],
  t_extra_cost='インターネット接続の通信料。LINE 公式アカウントの料金・AI（Claude・ChatGPT など）の利用料（いずれもお客さまのご契約）',
  t_env='Google スプレッドシートが使えるパソコン（最初の設定）、LINE 公式アカウント、AI のチャット',
  t_free='ご自身の事業の配信のために使うことは自由です（作った配信文は、お客さまのものです）。',
  t_liab='本キットをもとに作った配信文の内容と、その利用の結果（集客の成果、配信の遅れ・不達、LINE や Google の仕様変更・障害、アカウントの停止、第三者との権利の問題などを含む）について、当社は責任を負いません。',
  thanks_first='メールのリンクを開いて、「スプレッドシートを受け取る」から始めてください。',
 ),
}

KITS['douga'] = dict(
  name='止まらない動画',
  kind='声と図解の動画',
  title='止まらない動画｜話したいことを渡すと、声と図解アニメの動画ができる',
  desc='撮影も、動画の編集もなし。話したいことを AI に渡すと、台本ができ、声（AI の声・自分の録音・自分の声のクローンから選べる）が読み上げ、図解が動く字幕つきの動画・サムネ・YouTube のチャプターまでできます。あなたのパソコンで動くキット。買い切り・何本でも。',
  terms_version='2026-11-13',
  theme={'cream': '#F3EFFA', 'cream-2': '#E6DEF5', 'yellow': '#C9B8F0', 'coral': '#6A4BC4', 'line': '#E0D8F0', 'mint': '#6A4BC4', 'ng': '#C0392B'},
  foot_note='ElevenLabs は Eleven Labs, Inc.、Remotion は Remotion AG の商標です。本キットは、各社が提供するものではありません。',
  h1='話したいことを渡すと、<br><span class="mk">図解が動く</span><br>動画ができる。',
  sub='台本は、あなたの AI と。声は3つから選べます。<br>字幕と図解アニメがついた動画が、撮影も編集もなしでできます。',
  visual='''<figure class="flow" aria-label="できあがる動画の画面の例">
    <div class="pic" style="margin-top:0"><img src="/kit/douga/sample-slide.jpg" alt="動画の1場面。番組名、見出し「今日話すこと」、印がつく3項目、下に字幕" width="1200" height="675" style="display:block;width:100%;height:auto"></div>
    <figcaption>動画の1場面。項目が話に合わせて順に出て、印がつきます。字幕は台本どおり（架空の番組で作った例です）。</figcaption>
  </figure>''',
  what=['<b>動画の素</b>：AI が1問ずつ聞くので、答えるだけ',
        '<b>台本</b>：あなたの話し方で。読み間違えやすい言葉は、かなに直して',
        '<b>声</b>：AI の既製の声・自分で録音・自分の声のクローンの3つから',
        '<b>図解アニメ</b>：箇条書き・比べる・流れ・数字など、話に合わせて動く',
        '<b>動画・サムネ・チャプター</b>：字幕つきの横長の動画と、YouTube にそのまま出せる一式'],
  pains_h='動画や音声の発信、<br>こうなっていませんか。',
  pains=['話すのは得意なのに、録音と編集で止まる', '撮り直すたびに、1時間が消える', '顔を出すのは、まだちょっと', '文字だけのスライドの動画は、見てもらえない'],
  big='発信を止めないために、<br><span class="mk">撮らない・編集しない。</span>',
  steps_h='台本を作って、<br>OK を押すだけ。',
  steps=[('最初の準備をする', 'キットを保存して、Claude のデスクトップアプリ（Code）で開き、「始めたい」と送るだけ。道具はキットのフォルダの中に入るので、パソコンのパスワードは要りません。番組の名前・色・声の作り方も、ここで決めます。最初の1回、10〜15分ほどです。'),
         ('AI に聞かれたことに答える', '別の指示文を貼ると、AI が1問ずつ聞いてきます。答え終わると、テーマ・話の柱・使ってよい体験談・読み方がまとまった「動画の素」が1枚できます。'),
         ('台本を読んで、OK', '動画の素を渡すと、台本ができます。読んで直したら OK。声ができたら耳で確かめて、直したい文だけ作り直せます。有料の声（ElevenLabs）は、作る前に何文字ぶんかかるかが出て、OK するまで作りません。'),
         ('動画ができる', '話に合わせて図解が動き、字幕がついた動画（mp4）・サムネ・YouTube のチャプターができます。まず小さく書き出して確かめてから、本番を書き出します。画面だけの直しなら、声は作り直しません。')],
  media_tag='できるもの',
  media_h='YouTube にも、<br>音声番組にも。',
  media=[('動画', '横長 1920×1080・字幕と図解アニメつき'), ('サムネイル', 'その回の題で、番組の色に'), ('チャプター', 'YouTube の説明欄にそのまま'),
         ('図解の型', '箇条書き・比べる・流れ・数字など11種類'), ('番組の見た目', '名前・色・字の雰囲気を最初に決める'), ('声', '3つから選べて、回ごとに変えられる')],
  media_note='',
  extra_h='あなたのパソコンの中で、動きます。',
  extra='キットはあなたのパソコンに保存して使います。台本も声も動画も、声のサービスの鍵も、リミーのサーバーは通りません。だから月額がかからず、リミーに何があっても、動画は作り続けられます。',
  sample_html='''<div class="pic"><img src="/kit/douga/sample-thumb.jpg" alt="サムネイルの例。番組名「ひとり商いの10分」、第1回「この番組を、はじめます」" width="800" height="450" style="display:block;width:100%;height:auto"></div>
  <p class="btn-note">サムネイルの例（架空の番組で作ったもの）。色と番組名は、最初の準備で決めます。</p>''',
  need=['パソコン（Mac・Windows）。空き容量 5GB 以上。スマホでは動きません', 'Claude のデスクトップアプリの「Code」（Claude の有料プランで使えます。ChatGPT などのチャットでは動きません）', '道具（Node.js と動画の道具）は、キットのフォルダの中に入ります。パソコンのパスワードは要りません', '声は3つから：AI の既製の声（Google AI Studio の鍵。無料の範囲で使えます）／自分で録音（パソコンのマイクで可）／自分の声のクローン（ElevenLabs の有料プラン）', 'インターネット（字の読み込みと、AI の声に使います）'],
  ok=['話すことはあるのに、録音と編集で止まっている', 'YouTube や音声番組を、ひとりで続けたい', '顔出しなしで、声で伝えたい', 'Claude のアプリに、ひと言送るくらいならできる'],
  ng=['自分が映る、撮影した動画を作りたい', '自由に動くキャラクターや、凝った映像の編集をしたい', 'スマホだけで作りたい', '準備も台本も、誰かに代わりにやってほしい'],
  price_note='税込・買い切り・何本でも作れます',
  cta_note='買い切り・何本でも作れます',
  faq=[('月額はかかりますか？', '本キットの月額はかかりません。Claude の有料プランと、選んだ声のサービスの利用料は、お客さまのご契約です（購入欄に目安を載せています）。'),
       ('声のお金は、どのくらいかかりますか？', 'AI の既製の声（Google）は、無料の範囲で使えます。自分で録音すれば0円です。自分の声のクローン（ElevenLabs）は有料プランが要り、台本の1文字がおよそ1クレジット、5分の動画でおよそ1,500文字です。ElevenLabs は、声を作る前に何文字ぶんかかるかが必ず表示され、OK するまで作りません。'),
       ('どんな動画になりますか？', '話に合わせて、箇条書きに印がつく・左右で比べる・手順が流れる・数字が数え上がる、などの図解が動きます。番組の名前と色は最初に決めます。人物やキャラクターは出ません。'),
       ('パソコンが苦手でも使えますか？', 'Claude のアプリに「始めたい」と送れば、AI が1つずつ進めます。道具はキットのフォルダの中に入るので、パソコンのパスワードは要りません。止まったときは、キットが点検して直し方を出し、AI がそのとおりに直します。お客さまにお願いするのは、鍵を貼る・マイクを許可する・料金の確認など、ご本人にしかできないことだけです。'),
       ('ほかの人の声でも作れますか？', '自分の声のクローンを使うのは、ご本人の声か、本人の書面の同意がある場合だけです。有名人の声など、同意のない声では作れません。'),
       ('会社で使えますか？', '動画の書き出しに Remotion という道具を使います。個人・従業員3名以下の会社は無料で使えます。従業員4名以上の会社でお使いの場合は、Remotion の会社向けライセンス（有料）が別に必要です。'),
       ('台本は AI 任せで大丈夫ですか？', '声を作る前に、あなたが台本を読んで直す手順にしています。経歴・実績・体験談は、あなたが話したことだけを使うように決めています。'),
       ('使い方を質問できますか？', 'つまずいたら、公式LINE「しのみほ」に「相談」と送ってください。止まった画面のスクショを送ると、AI がこのキットの手順書をもとに、次にすることをお答えします。AI で解決しないときは、お支払いから30日以内なら、担当の者がトークでお返事します（作成代行・設定代行は付いていません）。'),
       ('返金はできますか？', 'デジタル商品のため、専用リンクをお送りしたあとの返金はできません。')],
  t_content=['本キットは、お客さまご自身の AI（Claude のデスクトップアプリの Code）に、台本づくりと動画づくりを進めさせるための指示書（ウェブページ）と、台本から音声と動画を作るプログラム一式（お客さまのパソコンに保存して使うもの）です。',
             'お渡しは、お客さま専用のリンク（プロンプトライブラリー）をメールでお送りし、そのページからプログラム一式を保存していただく方法で行います。',
             '本キットは「作り方」と「道具」をお渡しするものであり、当社が設定を代行すること、台本・音声・動画を作ること、声のクローンを作ることは含みません。音声は、お客さまが選んだ方法（お客さまの Google・ElevenLabs のアカウント、またはご自身の録音）で作られます。当社は台本・音声・動画・鍵を受け取りません。',
             '本数・長さの上限なく、何度でもお使いいただけます。指示書とプログラムの追加・修正（更新）は、同じリンクでご覧いただけます。保存済みのプログラムは自動では更新されません。新しい版は、同じリンクから保存し直してお使いいただけます。'],
  t_need=['パソコン、AI（Claude のデスクトップアプリ）、選んだ声のサービス（Google AI Studio・ElevenLabs）のアカウントは、お客さまご自身でご用意・ご契約ください。その利用料は、お客さまのご負担です。',
          '声のクローンに使えるのは、お客さまご自身の声、または本人から書面で同意を得た声だけです。他人の声を同意なくクローンすることはできません。',
          '声のサービスの鍵（API キー）は、お客さまご自身で管理してください。AI のチャットや他の人に渡さないでください。',
          '本キットは、動画の書き出しに Remotion（Remotion AG のソフトウェア）を使います。個人・従業員3名以下の会社・非営利団体は無料で使えます。従業員4名以上の会社でお使いの場合は、Remotion の会社向けライセンスを、お客さまご自身でご契約ください。',
          '作った動画・音声の内容は、お客さまの責任で確認し、各プラットフォームの規約と法令（著作権法・景品表示法・特定商取引法など）を守ってください。AI 音声であることを、聞き手に分かる形で示すことをおすすめします。'],
  cost=[('Claude（デスクトップアプリの Code）', '月20ドル・約3,000円＋税〜（Claude の有料プランが必要です）'), ('声（どれか1つ）：AI の既製の声（Google）', '0円〜（無料の範囲。有料の設定でも、5分の動画で数円〜十数円）'), ('声：自分で録音', '0円'), ('声：自分の声のクローン（ElevenLabs）', '月6ドル前後・約1,000円〜（有料プランが必要です）')],
  t_extra_cost='インターネット接続の通信料。AI（Claude）の利用料・声のサービス（Google・ElevenLabs）の利用料（いずれもお客さまのご契約。購入ページに目安を表示）。従業員4名以上の会社でお使いの場合の Remotion の会社向けライセンス料',
  t_env='パソコン（Mac：Apple シリコン／Intel、Windows 10・11）・空き容量 5GB 以上、Claude のデスクトップアプリ（Code）、インターネット。声を AI で作る場合は Google AI Studio か ElevenLabs のアカウント',
  t_free='ご自身の事業の発信のために使うことは自由です（作った台本・音声・動画・画像は、お客さまのものです）。',
  t_liab='本キットをもとに作った台本・音声・動画の内容と、その利用の結果（集客の成果、声のサービス・AI・動画の公開先の仕様変更・料金改定・障害、アカウントの停止、声や第三者との権利の問題などを含む）について、当社は責任を負いません。',
  thanks_first='メールのリンクを開いて、「キットを受け取る」から始めてください。パソコンで開くのがおすすめです。',
)

STYLE = '''<style>
:root{--cream:#FFF8E7;--cream-2:#FFF1CC;--yellow:#FFC93C;--coral:#FF7A59;--ink:#1F2A44;--ink-soft:#4A5470;--white:#FFFFFF;--line:#F0DFAF;--mint:#2E9D74;
  --round:"Zen Maru Gothic","Hiragino Maru Gothic ProN","Hiragino Sans",sans-serif}
*,*::before,*::after{box-sizing:border-box}
html{-webkit-text-size-adjust:100%;scroll-behavior:smooth;overflow-x:clip}
body{margin:0;background:var(--cream);color:var(--ink);font-family:var(--round);font-weight:500;font-size:17px;line-height:1.9;letter-spacing:.02em;-webkit-font-smoothing:antialiased;font-feature-settings:"palt" 1}
h1,h2,h3,p,ul,ol{margin:0}ul,ol{padding:0;list-style:none}a{color:inherit}
.wrap{max-width:720px;margin:0 auto;padding-inline:20px}
section{padding-block:64px}@media (max-width:600px){section{padding-block:52px}}
.mk{background:linear-gradient(transparent 58%,var(--yellow) 58%,var(--yellow) 92%,transparent 92%);padding:0 .1em}
.tag{display:inline-block;background:var(--ink);color:var(--yellow);font-weight:900;font-size:13px;letter-spacing:.08em;padding:4px 14px;border-radius:999px;transform:rotate(-2deg)}
.h2{font-weight:900;font-size:32px;line-height:1.45;margin-top:14px;text-wrap:balance}@media (max-width:600px){.h2{font-size:26px}}
.lead{font-size:17px;line-height:2;color:var(--ink-soft);margin-top:18px}
.hero{padding-block:40px 60px;position:relative;overflow:hidden}
.hero::after{content:"";position:absolute;right:-90px;top:-90px;width:260px;height:260px;border-radius:50%;background:var(--yellow);opacity:.55;z-index:0}
.hero .wrap{position:relative;z-index:1}
.badge{display:inline-flex;align-items:center;gap:8px;background:var(--white);border:2px solid var(--ink);border-radius:999px;padding:6px 16px 6px 8px;font-weight:900;font-size:15px;box-shadow:3px 3px 0 var(--ink)}
.badge small{display:block;font-size:11.5px;font-weight:700;line-height:1.3;color:var(--ink-soft)}
.badge i{width:26px;height:26px;border-radius:50%;background:var(--yellow);display:inline-grid;place-items:center;font-style:normal;font-size:14px}
.hero h1{font-weight:900;font-size:52px;line-height:1.3;margin-top:22px}@media (max-width:600px){.hero h1{font-size:40px}.hero h1 .h1s{font-size:.78em}}.nw{display:inline-block}
.hero .sub{font-size:18px;line-height:1.85;margin-top:18px;font-weight:700}@media (max-width:600px){.hero .sub{font-size:16px}}
.what{margin-top:26px;background:#fff;border:3px solid var(--ink);border-radius:22px;padding:18px 20px;box-shadow:5px 5px 0 var(--ink)}
.what li{position:relative;padding:7px 0 7px 30px;font-size:16px;line-height:1.6;border-bottom:2px dashed var(--line)}.what li:last-child{border-bottom:0}
.what li::before{content:"✓";position:absolute;left:2px;top:8px;width:20px;height:20px;border-radius:50%;background:var(--yellow);border:2px solid var(--ink);font-size:11px;font-weight:900;display:flex;align-items:center;justify-content:center;line-height:1}
.flow{margin:26px 0 0}.flow .cap{font-weight:900;font-size:15px;margin-bottom:8px}
.flow .sheet,.flow .phone{background:#fff;border:3px solid var(--ink);border-radius:22px;padding:14px 16px;box-shadow:5px 5px 0 var(--ink)}
.flow table{width:100%;border-collapse:collapse;font-size:13.5px;line-height:1.5}.flow th,.flow td{border:1px solid var(--line);padding:5px 7px;text-align:left;white-space:nowrap}.flow th{background:var(--cream-2);font-weight:900}.flow td:last-child{width:100%;white-space:normal}
.flow .arrow{text-align:center;color:var(--coral);font-size:22px;line-height:1;padding:12px 0 8px}
.talk{border-radius:14px;overflow:hidden;border:2px solid var(--ink)}.talk-h{background:var(--ink);color:#fff;font-weight:900;font-size:13.5px;padding:7px 12px}
.talk-b{background:#9BB5D6;padding:10px 12px 14px}.talk-b .day{width:max-content;margin:0 auto 10px;background:rgba(0,0,0,.28);color:#fff;font-size:12px;line-height:1.4;padding:2px 12px;border-radius:999px}
.talk-b .msg{display:flex;align-items:flex-end;gap:7px}.talk-b .msg i{flex:none;align-self:flex-start;width:32px;height:32px;border-radius:50%;background:#fff;border:2px solid var(--ink)}.talk-b .msg p{background:#fff;border-radius:14px;padding:9px 12px;font-size:14.5px;line-height:1.65;color:#222}.talk-b time{flex:none;font-size:11px;line-height:1.4;color:#fff}
.flow figcaption{margin-top:12px;text-align:center;font-size:12.5px;color:var(--ink-soft)}
.btn{display:flex;align-items:center;justify-content:center;gap:10px;width:100%;max-width:460px;margin:0 auto;padding:18px 20px;background:var(--coral);color:#fff;font:inherit;font-weight:900;font-size:18px;text-decoration:none;border:3px solid var(--ink);border-radius:999px;box-shadow:0 5px 0 var(--ink);cursor:pointer}
.btn:disabled{background:#B9B2A3;cursor:default}
.btn-note{text-align:center;font-size:13.5px;color:var(--ink-soft);margin-top:12px}.cta{margin-top:30px}
.white{background:var(--white);border-top:3px solid var(--ink);border-bottom:3px solid var(--ink)}
.todo{margin-top:26px;background:var(--cream-2);border:2.5px solid var(--ink);border-radius:20px;padding:16px 22px;transform:rotate(-1deg);box-shadow:5px 5px 0 var(--ink)}
.todo li{position:relative;padding:9px 0 9px 32px;font-weight:700;font-size:16.5px;border-bottom:1.5px dashed var(--line)}.todo li:last-child{border-bottom:0}
.todo li::before{content:"";position:absolute;left:2px;top:50%;margin-top:-10px;width:20px;height:20px;border:2.5px solid var(--ink);border-radius:6px;background:#fff}
.big{font-weight:900;font-size:28px;line-height:1.55;margin-top:34px;text-align:center}@media (max-width:600px){.big{font-size:23px}}
.steps{display:grid;gap:16px;margin-top:28px;counter-reset:s}
.step{background:#fff;border:2.5px solid var(--ink);border-radius:18px;padding:16px 18px 16px 70px;position:relative;box-shadow:4px 4px 0 var(--ink)}
.step::before{counter-increment:s;content:counter(s);position:absolute;left:16px;top:16px;width:40px;height:40px;border-radius:50%;background:var(--yellow);border:2px solid var(--ink);font-weight:900;font-size:19px;display:flex;align-items:center;justify-content:center}
.step b{display:block;font-weight:900;font-size:17.5px;line-height:1.5}.step p{font-size:15px;color:var(--ink-soft);line-height:1.8;margin-top:4px}
.pmock{background:#14213D;color:#fff;border-radius:16px;padding:16px 18px;margin:18px 0 6px;box-shadow:0 10px 26px rgba(20,33,61,.18)}
.pmock .pm-t{font-weight:900;font-size:15px;color:#fff}.pmock .pm-b{font-size:14px;line-height:1.8;color:#D6DEF0;margin-top:8px}
.pm-btns{display:flex;flex-wrap:wrap;gap:6px;margin-top:12px}.pm-btns span{background:var(--coral);color:#fff;font-size:12.5px;font-weight:700;border-radius:99px;padding:5px 11px}.pm-btns span:first-child{background:#fff;color:#14213D}
.pcards{display:grid;gap:14px;margin-top:22px}@media (min-width:640px){.pcards{grid-template-columns:repeat(2,minmax(0,1fr))}}
.pcard{background:#fff;border:2px solid var(--ink);border-radius:16px;padding:18px;display:flex;flex-direction:column;min-width:0}.pcard.main{box-shadow:4px 4px 0 var(--coral);border-color:var(--coral)}
.pcard .n{font-weight:900;font-size:20px;line-height:1.35}.pcard .l{font-size:14px;margin-top:4px;color:var(--ink-soft)}
.pcard ul{margin:12px 0 0;padding:0 0 0 1.1em;font-size:14px;line-height:1.75}.pcard .yen{font-weight:900;font-size:30px;margin:14px 0 10px;margin-top:auto;padding-top:14px}.pcard .yen small{font-size:13px;font-weight:700;margin-left:4px}.pcard .btn{text-align:center}
.media{display:grid;grid-template-columns:repeat(auto-fill,minmax(190px,1fr));gap:10px;margin-top:24px}
.pic{margin-top:24px;border:3px solid var(--ink);border-radius:22px;overflow:hidden;box-shadow:5px 5px 0 var(--ink);background:#fff}
.media svg{margin-bottom:8px}.sart{max-width:200px;margin-top:8px}
.media div{background:#fff;border:2px solid var(--ink);border-radius:14px;padding:10px 14px}.media b{display:block;font-weight:900}.media span{font-size:13.5px;color:var(--ink-soft)}
.box{margin-top:22px;background:#fff;border:2.5px solid var(--ink);border-radius:18px;padding:16px 20px}
.box li{position:relative;padding:5px 0 5px 22px;font-size:15.5px;line-height:1.7}.box li::before{content:"・";position:absolute;left:4px}
.fit{display:grid;grid-template-columns:1fr 1fr;gap:14px;margin-top:24px}@media (max-width:600px){.fit{grid-template-columns:1fr}}
.fit>div{background:#fff;border:2.5px solid var(--ink);border-radius:18px;padding:14px 18px}.fit .h{font-weight:900;margin-bottom:6px}.fit .ok .h{color:var(--mint)}.fit .ng .h{color:var(--ng,var(--coral))}
.fit li{font-size:15px;line-height:1.7;padding:4px 0 4px 18px;position:relative}.fit li::before{content:"・";position:absolute;left:0}
.buy{background:#fff;border:3px solid var(--ink);border-radius:24px;padding:26px 22px;box-shadow:6px 6px 0 var(--ink);margin-top:26px}
.refwho{text-align:center;font-weight:700;background:#fff;border:2px dashed var(--ink);border-radius:12px;padding:8px 12px;margin:0 0 12px}
.price{text-align:center;font-weight:900;font-size:40px;line-height:1.3}.price small{display:block;font-size:14px;font-weight:700;color:var(--ink-soft)}.price.tbd{font-size:22px}
[hidden]{display:none !important}
.payway{border:2px solid var(--ink);border-radius:14px;margin:16px 0 0;padding:8px 14px 10px;min-width:0}.payway legend{font-weight:700;font-size:14.5px;padding:0 6px}.buy .payway label{display:flex;gap:10px;align-items:flex-start;margin-top:8px;font-weight:500}.payway input{width:20px;height:20px;margin:2px 0 0;flex:none}
.bankbox{margin-top:18px}.bankbox summary{cursor:pointer;font-weight:700;text-decoration:underline}.bankbox .buy{margin-top:10px}
.buy label{display:block;font-weight:700;font-size:14.5px;margin-top:14px}
.buy input[type=text],.buy input[type=email]{width:100%;font:inherit;font-size:17px;padding:12px 14px;border:2px solid var(--ink);border-radius:12px;margin-top:4px;background:#fff}
.agree{display:flex !important;gap:10px;align-items:flex-start;font-weight:500 !important;line-height:1.7}
.cost{margin:20px 0 6px;padding:14px 16px;border:2px solid var(--coral);border-radius:14px;background:var(--cream)}.cost-h{font-weight:700;margin-bottom:6px}.cost table{width:100%;border-collapse:collapse;font-size:14px;line-height:1.7}.cost th,.cost td{text-align:left;vertical-align:top;padding:6px 0;border-top:1px solid var(--line)}.cost th{width:38%;padding-right:10px;font-weight:700}.cost-n{font-size:13px;color:var(--ink-soft);margin-top:8px;line-height:1.7}@media(max-width:520px){.cost th,.cost td{display:block;width:auto;padding:4px 0}.cost td{border-top:0;padding-bottom:8px}}.agree input{margin-top:6px;width:20px;height:20px;flex:none}
.err{color:#C0392B;font-weight:700;font-size:14px;min-height:1.2em;margin-top:10px;text-align:center}
.hp{position:absolute;left:-9999px}
.faq dt{font-weight:900;margin-top:20px}.faq dd{margin:4px 0 0;color:var(--ink-soft);font-size:15.5px}
footer{padding:30px 0 40px;font-size:13.5px;color:var(--ink-soft);text-align:center}footer a{margin:0 8px}
.doc h1{font-weight:900;font-size:28px;line-height:1.5;margin-top:10px}.doc h2{font-weight:900;font-size:19px;margin-top:30px}
.doc ol{list-style:decimal;padding-left:1.4em}.doc li{margin:4px 0;font-size:15.5px}
.doc table{width:100%;border-collapse:collapse;margin-top:14px;font-size:14.5px;background:#fff}.doc th,.doc td{border:1.5px solid var(--line);padding:8px 10px;text-align:left;vertical-align:top}.doc th{width:32%;background:var(--cream-2)}
</style>'''

KITS['meishi'] = dict(
  name='撮るだけ名刺帳',
  kind='名刺の管理',
  title='撮るだけ名刺帳｜名刺は、撮って LINE に送るだけ',
  desc='もらった名刺を撮って、自分の LINE に送るだけ。AI が読み取って名刺帳に入れ、ボタン1つで「組む相手」「お客さま」に振り分け。お礼メールの下書きまで。あなたの Google の中で動くので、月額はかかりません。買い切り・何枚でも。',
  terms_version='2026-11-13',
  theme={'cream': '#EEF2FB', 'cream-2': '#DEE6F7', 'yellow': '#A9BEEE', 'coral': '#2F5BB7', 'line': '#D3DCF0', 'mint': '#2F5BB7', 'ng': '#C0392B'},
  foot_note='LINE は LINEヤフー株式会社の商標または登録商標です。本キットは、LINEヤフー株式会社が提供するものではありません。',
  h1='名刺は、<br><span class="mk">撮って送るだけ。</span>',
  sub='読むのは、あなたの AI。しまうのは、あなたのスプレッドシート。<br>ボタン1つで「組む相手」と「お客さま」に分けられます。',
  visual='''<figure class="flow" aria-label="名刺の写真を LINE に送ると、名刺帳に入るイメージ">
    <div class="phone"><div class="cap">名刺の写真を、自分の LINE に送ると</div>
      <div class="talk"><div class="talk-h">あなたの名刺受付</div>
        <div class="talk-b"><div class="day">11月13日（木）</div>
          <div class="msg"><i></i><p>名刺帳に入れました。<br>👤 見本 花子<br>🏢 株式会社サンプル／人事部長<br><br>どこに入れますか？</p><time>18:42</time></div>
          <p style="margin:6px 0 0;font-size:13px;font-weight:700">［パートナー］［お客さま］［名刺帳だけ］［直す］</p></div></div></div>
    <div class="arrow" aria-hidden="true">▼</div>
    <div class="sheet"><div class="cap">あなたのスプレッドシートに入る</div>
      <table><tr><th>名前</th><th>会社</th><th>振り分け</th></tr>
      <tr><td>見本 花子</td><td>株式会社サンプル</td><td>パートナー</td></tr>
      <tr><td>試験 太郎</td><td>テスト商店</td><td>お客さま</td></tr>
      <tr><td>例 一郎</td><td>例示デザイン</td><td>名刺帳だけ</td></tr></table></div>
    <figcaption>画面はイメージです。名前・会社は架空の例です。</figcaption>
  </figure>''',
  what=['<b>撮って送るだけ</b>：裏表の2枚でも、何枚か並べた1枚でも',
        '<b>AI が読み取る</b>：名前・会社・役職・メール・電話・住所を、印字どおりに',
        '<b>ボタン1つで振り分け</b>：組む相手（パートナー）・お客さま・名刺帳だけ',
        '<b>会った場所も</b>：続けて一言送れば「会った場所・きっかけ」に',
        '<b>お礼メールの下書き</b>：その一言を材料に、Gmail に下書き。送るのはあなた'],
  pains_h='名刺、<br>こうなっていませんか。',
  pains=['交流会のたびに、名刺が机にたまる', '入力しようと思って、1か月たっている', '誰と、どこで会ったか思い出せない', 'お礼のメールを送りそびれる'],
  big='名刺を、<br><span class="mk">その日のうちに片づける。</span>',
  steps_h='最初に1回設定したら、<br>あとは送るだけ。',
  steps=[('最初の設定をする', 'スプレッドシートをコピーして、名刺専用の LINE 公式アカウント（無料）と、AI の API キーを用意します。AI が1つずつ案内するので、画面を見せながら進められます。最初の1回だけです。'),
         ('名刺を撮って送る', '帰りの電車で、名刺を撮って LINE に送ります。数秒で、読み取った名前と会社が返ってきます。'),
         ('ボタンを押して、一言送る', '［パートナー］［お客さま］［名刺帳だけ］から1つ押して、会った場所や話したことを一言。お礼メールの下書きが Gmail にできます。'),
         ('週に1回、次の一手', 'たまった人の一覧を AI に見せて、今週誰に連絡するかと、その文を決めます（指示文つき）。')],
  media_tag='ついてくるもの',
  media_h='たまらないように、<br>見張りつき。',
  media=[('同じ人は増やさない', 'もう一度送っても、行は1つのまま'), ('裏面もまとめる', '続けて送った裏面は同じ行に'), ('直せる', '［直す］を押して「会社名は○○」と送るだけ'),
         ('シートでも振り分け', '名刺帳の「振り分け」で選んでも同じ'), ('振り分け忘れ', '残っていると、朝にメールで'), ('名刺の画像', 'あなたのドライブに保存')],
  extra_h='あなたの Google の中で、動きます。',
  extra='スプレッドシートをコピーして使うので、リミーのサーバーは通りません。名刺の画像も、相手の連絡先も、トークンも、あなたの Google の中だけにあります。だから月額がかからず、リミーに何があっても、名刺帳は止まりません。',
  need=['LINE のアカウントと、名刺専用の LINE 公式アカウント（無料で作れます）', 'Google アカウント（無料のもので動きます。会社のアカウントではなく、個人の Gmail で）', 'AI の API キー（Claude か Gemini）。Claude なら名刺1枚あたり1〜2円ほど。Gemini は無料の範囲でも使えます', 'AI のチャット（最初の設定の案内に使います。Claude・ChatGPT など）', 'パソコン（最初の設定に使います）'],
  ok=['交流会・セミナー・商談で、名刺が増えてきた', 'ひとりで事業をしていて、入力に時間をかけたくない', '組む相手とお客さまを、分けて覚えておきたい', '名刺管理アプリの月額を、増やしたくない'],
  ng=['チームの何人かで、同じ名刺帳を使いたい', 'エルメ・Lステップなどとつないでいる LINE 公式アカウントで受け取りたい（名刺専用のアカウントを作れば使えます）', '設定も入力も、誰かに代わりにやってほしい'],
  price_note='税込・買い切り・何枚でも使えます',
  faq=[('月額はかかりますか？', '本キットの月額はかかりません。名刺を読み取る AI の API（Claude か Gemini）の利用料は、お客さまのご契約です。Claude なら名刺1枚あたり1〜2円ほどです。'),
       ('いま使っている LINE 公式アカウントで受け取れますか？', '名刺専用に新しく1つ作ることをおすすめします（無料）。お客さまに配信しているアカウントや、ほかのツールとつないでいるアカウントを使うと、そのツールが止まります。'),
       ('LINE の通数を使いますか？', '名刺への返事（読み取り結果とボタン）は、通数を使いません。振り分け忘れのお知らせはメールで届きます。'),
       ('相手の連絡先は、どこに置かれますか？', 'あなたのスプレッドシートと Google ドライブの中だけです。リミーには届きません。読み取りのときだけ、あなたが選んだ AI（Claude か Gemini）に画像が送られます。Gemini の無料の範囲では、画像が Google のサービス改善に使われることがあるため、気になる方は Claude か、Gemini の有料の設定をお使いください。'),
       ('相手にメールが勝手に届きませんか？', '届きません。お礼メールは Gmail の下書きになるだけで、送るのはあなたです。'),
       ('使い方を質問できますか？', 'つまずいたら、公式LINE「しのみほ」に「相談」と送ってください。止まった画面のスクショを送ると、AI がこのキットの手順書をもとに、次に押す場所をお答えします。AI で解決しないときは、お支払いから30日以内なら、担当の者がトークでお返事します（作成代行・設定代行は付いていません）。'),
       ('返金はできますか？', 'デジタル商品のため、専用リンクをお送りしたあとの返金はできません。')],
  t_content=['本キットは、名刺の写真を LINE 公式アカウントで受け取り、AI で読み取ってスプレッドシートに記録する仕組みが入ったスプレッドシート（お客さまの Google アカウントにコピーして使うもの）と、その設定と使い方をお客さまご自身の AI に案内させるための指示書（ウェブページ）です。',
             'お渡しは、お客さま専用のリンク（プロンプトライブラリー）をメールでお送りする方法で行います。',
             '本キットは「仕組み」と「作り方」をお渡しするものであり、当社が設定を代行すること、名刺を入力すること、メールを送ることは含みません。記録は、お客さまの Google アカウントと LINE 公式アカウントで行われます。当社は名刺の画像・内容・トークン・API キーを受け取りません。',
             '回数の上限なく、何枚でもお使いいただけます。指示書の追加・修正（更新）は、同じリンクでご覧いただけます。コピー済みのスプレッドシートは更新されません。新しい版は、同じリンクからコピーし直してお使いいただけます。'],
  t_need=['LINE 公式アカウント、Google アカウント、AI の API（Claude か Gemini）と AI のチャットのアカウントは、お客さまご自身でご用意・ご契約ください。その利用料は、お客さまのご負担です。',
          '名刺に載っている個人情報は、お客さまの責任で、個人情報保護法などの法令に沿って取り扱ってください。読み取りのため、名刺の画像はお客さまが選んだ AI の提供元に送られます。その取り扱いは各提供元の規約によります（Gemini の無料の範囲では、サービス改善に使われることがあります）。',
          'トークンと API キーは、お客さまご自身で管理してください。AI のチャットや他の人に渡さないでください。',
          'お礼メールの下書きは AI が作るものです。送る前に、お客さまご自身で内容を確かめてください。'],
  cost=[('名刺を読む AI（Claude か Gemini の API）', 'Claude：名刺1枚あたり1〜2円（100枚で100〜200円）／Gemini：無料の範囲でも使えます'), ('LINE 公式アカウント', '0円（名刺への返事は通数を使いません）'), ('AI のチャット（最初の設定の案内）', '0円〜（無料の範囲でも）')],
  t_extra_cost='インターネット接続の通信料。AI の API（Claude・Gemini）の利用料・LINE 公式アカウントの料金（いずれもお客さまのご契約）',
  t_env='Google スプレッドシートが使えるパソコン（最初の設定）、LINE 公式アカウント、AI の API キー（Claude か Gemini）、AI のチャット',
  t_free='ご自身の事業の名刺の管理のために使うことは自由です（記録した内容は、お客さまのものです）。',
  t_liab='本キットで記録した内容と、その利用の結果（読み取りの誤り、記録の遅れ・漏れ、LINE・Google・AI の提供元の仕様変更・料金改定・障害、アカウントの停止、個人情報や第三者との権利の問題などを含む）について、当社は責任を負いません。',
  thanks_first='メールのリンクを開いて、「スプレッドシートを受け取る」から始めてください。パソコンで開くのがおすすめです。',
)

KITS['prompt'] = dict(
  sample_html='<div class="cta"><a class="btn" href="https://koza.remenow.tokyo/sample" target="_blank" rel="noopener">中身を少し見てみる →</a><p class="btn-note">1本は全文、ほかは書き出しをお試しいただけます。登録はいりません。</p></div>',
  name='そのまま使えるAIプロンプト',
  kind='AIプロンプト集',
  title='そのまま使えるAIプロンプト｜作業は AI に。お客さまとの時間は、あなたに。',
  desc='手順書、定型文、判断基準、告知文。作業は AI に渡して、お客さまとの時間を増やす、貼って使える AIプロンプトです。芯の20本と全部の2つから選べます。',
  terms_version='2026-11-07',
  theme={'cream': '#EEF2FB', 'cream-2': '#DEE6F7', 'yellow': '#A9BEEE', 'coral': '#3457C8', 'line': '#D3DCF0', 'mint': '#3457C8', 'ng': '#C0392B'},
  h1='作業は AI に。<br><span class="mk h1s">お客さまとの時間は、<br>あなたに。</span>',
  sub='手順書、定型文、判断基準、告知文。<br>貼って、聞かれたことに答えるだけで、<span class="nw">AI に渡せる形になります。</span><br>空いた時間は、<span class="nw">個別面談の準備とふり返りに。</span>',
  cta_note='お支払いのあと、すぐ使えます',
  visual='<div class="pic" style="background:#DEE6F7">' + ART.hero() + '</div>',
  pains_art=ART.nayami(),
  what=['<b>貼るだけ</b>：コピーして、パソコンの AI のアプリに貼れば始められる',
        '<b>聞かれて答える</b>：AI が1つずつ確かめながら進む',
        '<b>あなたの事業の形に</b>：答えた内容で、自分のものができる'],
  pains_h='AI を使っているのに、<br>こうなっていませんか。',
  pains=['AI に何をどう頼めばいいか、毎回ゼロから考えている', 'ネットのプロンプトを試しても、自分の仕事に合わない', '新しいツールが出るたびに、覚えることが増える', '作りたいものはあるのに、人に頼むほどでもない'],
  big='ツールを覚えるのではなく、<br><span class="mk">決め方を書いて、AI に渡す。</span>',
  steps_h='ご自身の AI に、<br>貼るだけ。',
  steps=[('専用ページを開く', 'お支払いのあと、AIプロンプトが並んだページの URL と合言葉をお渡しします。'),
         ('作りたいものを選ぶ', '「手順書」「告知文」「診断ツール」など、作りたいものの名前から選びます。'),
         ('AI のアプリに貼る', '「コピーする」を押して、パソコンに入れた AI のアプリ（Claude の「Code」か ChatGPT の「Codex」）に貼ります。入れ方は、専用ページの一番上に Mac・Windows 別に書いてあります。'),
         ('聞かれたことに答える', 'AI が確かめながら進めます。できたものを読んで直せば、ご自身の事業の形になります。')],
  media_tag='作れるもの',
  media_h='話して1枚から。<br>慣れたら、動く仕組みまで。',
  media=[('決める', '仕事の線引き、判断基準シート'), ('型にする', '手順書、定型文集、1枚の提案書'), ('広める', '告知文、投稿の文章、媒体ごとの書き分け'),
         ('回す', '毎週30分の型、メモから1ページまとめ'), ('売る［Code］', '診断ツール、サービスの LP、セミナー資料。Claude Code などを使う方に'), ('つなぐ［接続］', 'LINE 配信、SNS 自動投稿。外部サービスとの連携が要ります')],
  media_art=[ART.s_kijun(), ART.s_tejun(), ART.s_post(), ART.s_ai(), ART.s_shindan(), ART.s_line()],
  media_note='画像はできあがりの例です。どの本も、パソコンに入れた AI のアプリ（Claude の「Code」か ChatGPT の「Codex」）で使います。［接続］の本は、さらに外部サービスとの連携が必要です。',
  steps_art=[ART.step_pick(), ART.step_paste(), ART.step_answer(), ART.step_done()],
  extra_h='あなたのパソコンの AI で動きます。',
  extra='AIプロンプトは、パソコンに入れる AI のアプリ（Claude の「Code」か ChatGPT の「Codex」）で使います。ブラウザのチャットではなく、ファイルを作って動くところまで進める「AI エージェント」です。こちらのサーバーは通らないので、あなたの事業の内容は、あなたの AI の中だけで扱えます。',
  need=['パソコン（Mac か Windows）', 'AI のアプリ（Claude か ChatGPT）と、その有料プラン（「Code」「Codex」を使うため。利用料はお客さまのご契約です）'],
  ok=['自分の決め方や仕事を、AI で形にしたい', 'コンサルは受けず、自分のペースで進めたい', 'ツールの月額を、増やしたくない'],
  ng=['作るのも直すのも、誰かに代わりにやってほしい', '個別に質問しながら進めたい'],
  buy_note='クレジットカードでお支払いいただけます（税込）。',
  plans=[dict(name='芯の20本', price='33,000', lead='まず、自分の決め方を紙に出したい方に',
              items=['引き受ける仕事の線引き、判断基準シート', '手順書、定型文集、1枚の提案書', '告知文', 'セミナー資料［Code］', 'SNS 毎朝の自動投稿［接続］', '7問の診断ツール、サービスの LP［Code］', '毎週30分の型、AI分身［Code］'],
              url='https://buy.stripe.com/aFabJ06Sh6laekcezA0gw04', form='prompt-core', btn='芯の20本を申し込む'),
         dict(name='全部（100本以上）＋更新1年', price='66,000', lead='配信・商品・事務まで、仕組みにしたい方に', main=True,
              items=['芯の20本のすべて', '自分の声の動画、音声番組［Code］', '公式LINE のキーワード返信と配信［接続］', '講座キット（全3回）', '聞かれても困らない答え方カード', 'この先1年、足した分もそのまま届く'],
              url='https://buy.stripe.com/fZufZg4K938Yb802QS0gw05', form='prompt-all', btn='全部を申し込む')],
  plans_after='本は毎月増えています。',
  faq=[('ChatGPT でも使えますか？', '使えます。ChatGPT のデスクトップアプリを入れて、その中の「Codex」に貼ります。ブラウザのチャットではなく、パソコンのアプリで使ってください。'),
       ('届いたら、どう使いますか？', '専用ページの一番上の「まず最初に読んでください」から始めます。アプリの入れ方（Mac・Windows 別）、最初の練習、毎回の使い方が書いてあります。不安な方向けの動画講座も案内しています。'),
       ('AI に慣れていなくても使えますか？', '初心者でも実装できる設計になっています。AI が1つずつ確かめながら進めるので、聞かれたことに答えていくだけで形になります。'),
       ('コンサルとの違いは？', 'これは、ご自身で進める方のための商品です。一緒に決めて形にしたい方は、コンサルティングをご覧ください。コンサルの上位コースには、このAIプロンプトが込みになっています。'),
       ('返金はできますか？', 'デジタル商品のため、ページの URL と合言葉をお渡ししたあとの返金はできません。')],
  t_content=['本キットは、お客さまご自身の AI に貼って使う指示書（AIプロンプト）を、ウェブページでご覧いただく商品です。「芯の20本」と「全部」の2つがあります。',
             'お渡しは、お支払いの完了後に、専用ページの URL と合言葉をご案内する方法で行います。',
             '本キットは「作り方」をお渡しするものであり、当社が資料・仕組みなどを作ること、設定や公開を行うことは含みません。',
             '「全部」は、ご購入から1年の間に足したAIプロンプトも、同じページでご覧いただけます。'],
  t_need=['AI（Claude・ChatGPT・Claude Code・Codex など）のアカウントは、お客さまご自身でご用意・ご契約ください。その利用料はお客さまのご負担です。',
          'AIプロンプトで作ったものに使う外部サービスのアカウントと操作は、お客さまご自身で行ってください。'],
  t_free='ご自身の事業のために作ったものは、自由にお使いいただけます。',
  t_liab='本キットをもとに作ったものの内容と、その利用の結果（成果、外部サービスの仕様変更、第三者との権利の問題などを含む）について、当社は責任を負いません。AI の出力は、お客さまご自身で確認してください。',
  t_extra_cost='インターネット接続の通信料。AI（Claude・ChatGPT など）の利用料（お客さまのご契約）',
  t_env='最新のWebブラウザ（Chrome・Safari・Firefox・Edge）と、AI のチャットまたは Claude Code・Codex',
  t_pay='クレジットカード（Stripe）', t_time='ご購入時に決済されます',
  t_deliver='決済の完了後、ただちに専用ページの URL と合言葉をご案内します',
  t_refund='デジタル商品のため、URL と合言葉をお渡ししたあとの返品・返金はできません（当社の都合でお渡しできない場合は全額返金）',
  no_thanks=True,
)

# AIエージェントの入り口（全10話・2026-11-13 社長「入り口の入り口と概念を伝える講座。第1話だけ期間限定で無料、12/3 エースケさんとの会で販売」）
#   動画は 100nen-audio の k201〜k210（YouTube 限定公開）。第1話の動画 ID は youtube/k201.txt から読む。値段は KIT_NYUMON_AMOUNT（空＝準備中）
def _yt(k):
    p = os.path.expanduser(f'~/belong-diagnosis/reme-brand-2026-09/100nen-audio/youtube/{k}.txt')
    if not os.path.exists(p): return None
    import re as _re
    m = _re.search(r'youtu\.be/([A-Za-z0-9_-]{6,})', open(p, encoding='utf-8').readline())
    return m.group(1) if m else None
_EP1 = _yt('k201')
_EP1_HTML = (f'<figure style="margin:26px 0 8px"><div style="position:relative;padding-top:56.25%;border-radius:14px;overflow:hidden;background:#000">'
             f'<iframe src="https://www.youtube-nocookie.com/embed/{_EP1}" title="AIエージェントの入り口 第1話" style="position:absolute;inset:0;width:100%;height:100%;border:0" allow="encrypted-media; picture-in-picture" allowfullscreen loading="lazy"></iframe></div>'
             '<figcaption style="font-size:13px;margin-top:8px;color:var(--ink-soft)">第1話「AIエージェントって、何？」（3分）。チャットとの違い、どこで話しかけるのか（デスクトップ版の「コード」）、会でよく出る質問まで。期間限定で、無料で公開しています。</figcaption></figure>') if _EP1 else ''
KITS['nyumon'] = dict(
  name='AIエージェントの入り口',
  kind='はじめに＋全10話の動画講座',
  title='AIエージェントの入り口｜ChatGPT・Claudeで始める初心者のための生成AI入門',
  desc='エンジニア経験ゼロでも、50歳からでも大丈夫。AIエージェントは、特別なコードを打つものではありません。やることは、いつものチャットと同じ会話だけ。何が違うのか、何を頼めるのか、どう入れて最初のひと言を送るのかを、1本5分ほど・全10話の動画でお伝えします。各話の「やってみよう」は、いつもの AI に1行送るだけ。',
  terms_version='2026-11-14',
  theme={'cream': '#EEF3FB', 'cream-2': '#DCE6F6', 'yellow': '#A9C4F0', 'coral': '#2F5FB3', 'line': '#CCD9EE', 'mint': '#2F5FB3', 'ng': '#C0392B'},
  h1='AI<wbr>エージェントは、<br><span class="mk">会話だけ</span>で<br>はじめられる。',
  sub='<b>エンジニアではない私</b>が、毎朝の予定の確認から、動画づくりと配信まで、AIエージェントに任せています。<br>特別なコードは、いりません。<br>その入り口を、全10話の動画で全部お見せします。',
  visual=_EP1_HTML,
  what=['<b>何か</b>：チャットは「答えてくれる」、エージェントは「やってくれる」',
        '<b>何を頼めるか</b>：予定・メール・営業の準備・動画の配信まで、実際の毎日で',
        '<b>どう始めるか</b>：選び方・お金の目安・アプリの入れ方・最初のひと言',
        '<b>うまく使う考え方</b>：覚えてもらう・完成形から頼む・「いつものセット」で AI社員に'],
  cta_note='第1話は、期間限定で無料公開中です',
  pains_h='AIエージェント、<br>こう思っていませんか。',
  pains=['特別なコードを、打ち込まないといけない', 'エンジニアの道具で、自分には関係ない', '設定がむずかしそうで、手を出していない', 'いま使っているのが、ウェブ版かアプリかも分からない'],
  big='やることは、<br><span class="mk">いつもの会話と同じ。</span>',
  steps_h='1本5分ほど。<br>見て、1行だけ、送ってみる。',
  steps=[('第1〜3話：AIエージェントって、何？', 'チャットとの違い。実際に何を頼めるのか。なぜ今、誰でもできるようになったのか。できないことも、正直にお伝えします。'),
         ('第4〜6話：入れて、話しかける', 'Claude と ChatGPT のどちらを選ぶか、お金の目安。アプリの入れ方。「コード」を開いて、最初のひと言を送るまで。'),
         ('第7〜9話：うまく使う考え方', '使うほど事業を分かってくれる理由。完成形から頼むこと。「いつものセット」を約束すると、AI社員になること。'),
         ('第10話：全部、自分で作らなくていい', 'あるものを借りて、浮いた時間をお客さまと向き合う時間に。次の一歩を決めて終わります。')],
  media_tag='はじめに＋全10話',
  media_h='1本4〜5分、<br>全部で約50分。',
  media=[('はじめに', 'この講座の進め方。エンジニア歴ゼロ・50代の私が、なぜ作ったか'), ('第1話', 'AIエージェントって、何？チャットとの違いと、入り口（無料）'), ('第2話', 'エージェントは「社員」。何を頼めるの？'), ('第3話', 'なぜ今、誰でもできる？できないことは？'),
         ('第4話', 'どれを選ぶ？お金はいくら？'), ('第5話', 'アプリを入れる'), ('第6話', '「コード」を開いて、最初のひと言'),
         ('第7話', '使うほど、事業を分かってくれる'), ('第8話', '完成形から話す。分からなければ画面で聞く'), ('第9話', '「いつものセット」を約束すると、AI社員になる'),
         ('第10話', '全部、自分で作らなくていい')],
  media_note='各話の後半は「やってみよう」。いつもの AI（ウェブ版・無料のプランでも大丈夫）に、例の文を1行送るだけです。各話のページには、もっとやってみたい方向けに、AI にそのまま貼れる指示文もついています。',
  extra_h='教えるのは、エンジニアではない人です。',
  extra='しのみほ（四戸美穂）は、エンジニアではありません。それでも、毎朝の予定の確認、メールの下書き、営業先の一覧づくり、週2回の動画づくりと6か所への配信まで、AIエージェントに任せています。全部、会話で作ってきました。その入り口を、むずかしい言葉を使わずにお伝えします。',
  need=['パソコン（Mac か Windows）。動画はスマホでも見られます', 'Claude か ChatGPT のアカウント', 'エージェントとして使うには、多くの場合 AI の有料プランが要ります（Claude は月20ドルから。ChatGPT の Codex は無料でも少し試せます）。料金は変わることがあるので、公式の画面でご確認ください。AI の利用料は、ご自身のご契約です'],
  ok=['ChatGPT や Claude のチャットは使っている', 'AIエージェントが気になるけど、何から始めればいいか分からない', 'むずかしい設定の話より、まず「どういうものか」を知りたい', 'ひとりで事業をしていて、手を動かす時間を減らしたい'],
  ng=['プログラミングを本格的に学びたい', '自分の代わりに、設定や構築をしてほしい', 'すでに Claude Code や Codex を毎日使っている'],
  price_note='税込・買い切り・何度でも見られます',
  faq=[('パソコンにくわしくなくても大丈夫ですか？', '大丈夫です。打ち込むのは普通の日本語だけです。アプリの入れ方も、画面のどこを押すかでお伝えします。止まったときは、その画面を撮って AI に見せる方法もお伝えします。'),
       ('Claude と ChatGPT、どちらで見ればいいですか？', 'どちらでも大丈夫です。両方の始め方をお伝えします。いつも話しかけている方から始めるのがおすすめです。'),
       ('お金は、講座の代金のほかにかかりますか？', 'AI のアカウントの料金がかかることがあります（ご自身のご契約）。エージェントとして使うには、多くの場合、有料プランが要ります。講座の中で、いちばん安く始める順番もお伝えします。'),
       ('見られる期間は？', '期間の区切りはありません。何度でも見返せます。'),
       ('使い方を質問できますか？', 'つまずいたら、公式LINE「しのみほ」に「相談」と送ってください。AI がいつでもお答えします。AI で解決しないときは、お支払いから30日以内なら、担当の者がトークでお返事します。個別の設定代行・構築代行は付いていません。'),
       ('返金はできますか？', 'デジタル商品のため、専用リンクをお送りしたあとの返金はできません。')],
  t_content=['本講座は、AIエージェントとは何か、どう始めるかを伝える動画（はじめに＋全10話）と、各話の指示文（ウェブページ）です。',
             'お渡しは、お客さま専用のリンク（プロンプトライブラリー）をメールでお送りする方法で行います。',
             '本講座は「考え方と始め方」をお伝えするものであり、当社が設定・構築を代行すること、成果を保証することは含みません。',
             '期間の区切りなく、何度でもご覧いただけます。内容の追加・修正（更新）は、同じリンクでご覧いただけます。'],
  t_need=['AI（Claude・ChatGPT など）のアカウントは、お客さまご自身でご用意・ご契約ください。その利用料は、お客さまのご負担です。',
          'AI のアプリを入れる・設定するなどの操作は、お客さまご自身の判断と責任で行ってください。'],
  cost=[('AI のアカウント（Claude・ChatGPT など）', '見るだけなら0円。エージェントとして使うには、多くの場合 有料プラン（Claude は月20ドル・約3,000円＋税から）')],
  t_extra_cost='インターネット接続の通信料。AI（Claude・ChatGPT など）の利用料（お客さまのご契約）',
  t_env='最新のWebブラウザ（Chrome・Safari・Firefox・Edge）。AI のアプリを入れるには、Mac か Windows のパソコン',
  t_free='講座で学んだことを、ご自身の事業に使うことは自由です。',
  t_liab='本講座の内容をもとに行った操作・設定と、その結果（AI の誤り、外部サービスの仕様変更・料金の変更・障害などを含む）について、当社は責任を負いません。',
  thanks_first='メールのリンクを開いて、「はじめに」から順にご覧ください。',
)

# 止まらない講座（2026-12-01 社長「ユーデミーの講座制作キットも。止まらないシリーズで需要があります」）。
#   Udemy の動画講座を、企画→全話の台本→声→図解アニメの動画→Udemy に出す一式と審査前の点検まで、お客さまのパソコンで作る。
#   原本 ~/tomaranai-koza（止まらない動画 v2 がもと）。申込の口は line-worker の KITS.kouza（KIT_KOUZA_AMOUNT・キット同額 39,800円）。
#   渡すのはプロンプトライブラリーのコース kouza（受け取りページ /tools/kouza.html・指示文 141・142）。
KITS['kouza'] = dict(
  name='止まらない講座',
  kind='AIで作るUdemy講座',
  title='止まらない講座｜AIで作るUdemy講座',
  desc='撮影も、動画の編集もなし。届けたいことを AI に話すと、全10話ほどの構成・台本・声・図解アニメの動画、Udemy に貼る紹介文とコース画像、審査の前の点検まで。実際に Udemy で講座を出して、差し戻されたことまで入れたキット。買い切り・何講座でも。',
  terms_version='2026-12-01',
  theme={'cream': '#EEF4FB', 'cream-2': '#DCE8F6', 'yellow': '#A9C7EC', 'coral': '#2F5FB3', 'line': '#D5E2F2', 'mint': '#2F5FB3', 'ng': '#C0392B'},
  foot_note='Udemy は Udemy, Inc.、ElevenLabs は Eleven Labs, Inc.、Remotion は Remotion AG の商標です。本キットは、各社が提供するものではありません。',
  h1='撮らない、<br>編集しない。<br><span class="mk">AIでサクッと</span><br>Udemy講座。',
  sub='構成・台本・声・動画・紹介文・審査前の点検まで。<br>あなたは話して、確かめて、OK を出すだけ。',
  visual='''<figure class="flow" aria-label="この作り方で Udemy に出した講座の実例">
    <div class="pic" style="margin-top:0"><video controls playsinline preload="none" poster="/kit/kouza/jirei-poster.jpg" width="1280" height="720" style="display:block;width:100%;height:auto;background:#EEF4FB"><source src="/kit/kouza/jirei-promo.mp4" type="video/mp4"></video></div>
    <figcaption>実例：しのみほがこの作り方で作り、Udemy で公開している講座「AIエージェントの入り口」のプロモーション動画（1分）。撮影も編集もしていません。</figcaption>
    <a class="btn" href="https://www.udemy.com/course/aiai-fuu/" target="_blank" rel="noopener" style="margin-top:16px;background:#fff;color:var(--ink)">Udemy の講座ページを見る →</a>
  </figure>''',
  what=['<b>企画</b>：Udemy で売れている講座を調べて、需要を確かめてから、はじめに＋全10話の構成に',
        '<b>台本</b>：全話を通しで読める確認用ページつき。あなたが話していないことは書かない',
        '<b>声と動画</b>：AI の声・自分の録音・自分の声のクローンから選べる。図解が動く、字幕つきの動画',
        '<b>Udemy の一式</b>：並び順の動画・コース画像・紹介文と学べることを、画面の順に字数つきで',
        '<b>審査の前の点検</b>：実際に差し戻されたこと（無料プレビューの多すぎ・AI の表示など）を先に止める'],
  pains_h='講座づくり、<br>こうなっていませんか。',
  pains=['教えられることはあるのに、構成を考えるところで止まる', '1話撮るたびに、言い間違いで撮り直し', '動画の編集と、Udemy の登録画面で力尽きる', '審査で差し戻されて、何を直せばいいか分からない'],
  big='講座を止めないために、<br><span class="mk">撮らない・編集しない・迷わない。</span>',
  steps_h='話して、確かめて、<br>OK を押すだけ。',
  # 2026-12-02 社長「みなさんキットの中身を知ってから購入したい。LP にキットの中身とどうやって作るのかの動画を」。
  #   原本 ~/belong-diagnosis/reme-brand-2026-09/100nen-audio/scripts/kz001.json（声）・100nen-video/remotion/boards/kz001.json（絵）→ out/kz001.mp4 を 720p にしたもの
  steps_video='''<figure class="flow" style="margin:0 0 28px" aria-label="キットの中身と作り方の動画">
    <div class="pic" style="margin-top:0"><video controls playsinline preload="none" poster="/kit/kouza/nakami-poster.jpg" width="1280" height="720" style="display:block;width:100%;height:auto;background:#EEF4FB"><source src="/kit/kouza/nakami.mp4" type="video/mp4"></video></div>
    <figcaption>動画で見る：キットの中身と、作り方（3分）。キットに入っているもの、4つの手順、できる登録シートと審査の前の点検の画面まで。</figcaption>
  </figure>''',
  steps=[('最初の準備をする', 'キットを保存して、Claude のデスクトップアプリ（Code）で開き、指示文を貼るだけ。道具はキットのフォルダの中に入るので、パソコンのパスワードは要りません。講座の色・声の作り方も、ここで決めます。15分ほどです。'),
         ('AI と企画する', 'AI が1問ずつ聞いてきます（テーマ・届けたい人・その人の実際の質問・あなたの実例）。Udemy で売れている講座を調べて需要を確かめ、はじめに＋全10話の構成と講座名の案を出します。'),
         ('台本・声・動画を確かめる', '全話の台本は、通しで読める確認用ページで。1話目の声と動画を確かめて OK すれば、あとは全話とプロモーション動画を書き出します。有料の声（ElevenLabs）は、作る前に何文字ぶんかかるかが出て、OK するまで作りません。'),
         ('Udemy に入れて、審査へ', 'キットが Udemy に出す一式を作って点検します。✖ が無くなったら、登録シートの順に Udemy の画面へ貼って、審査に出します（画面の操作と提出はご本人）。差し戻されたら、指摘の文を AI に貼るだけ。')],
  media_tag='できるもの',
  media_h='Udemy に出すものが、<br>全部そろう。',
  media=[('全話の動画', 'はじめに＋全10話ほど・声＋図解アニメ＋字幕（1920×1080）'), ('プロモーション動画', '紹介ページの一番上で流れる1〜2分'), ('コース画像', '750×422・講座の色で'),
         ('登録シート', 'タイトル・説明・学べること・対象・講師紹介・メッセージ・ボーナスレクチャーを、画面の順に字数つきで'), ('台本の確認用ページ', '全話を通しで読んで、直すところを伝える'), ('審査の前の点検', '講義5本以上・合計30分以上・無料プレビュー2本まで・音と画面のずれ・AI の表示・リンクの置き場所')],
  media_note='',
  extra_h='実際に3本出して、つまずいたことを全部入れました。',
  extra='作り手の私たちが、このやり方で Udemy に講座を3本出しました。無料プレビューが多すぎて差し戻された、AI を使っていることの表示を指摘された、声の速さを変えたら音と画面がずれた──そうしたことを、キットの点検が審査の前に止めます。キットはあなたのパソコンで動き、台本・声・動画・鍵はリミーのサーバーを通りません。',
  sample_html='''<div class="pic"><img src="/kit/kouza/sample-check-seo.jpg" alt="審査の前の点検の画面。項目ごとに✔と✖が並び、✖には直し方が出る" width="1000" height="940" style="display:block;width:100%;height:auto"></div>
  <p class="btn-note">審査の前の点検の例（短い見本の講座で動かしたので、合計30分に足りないなどの ✖ が出ています）。✖ には直し方が出て、AI がそのとおりに直します。</p>''',
  need=['パソコン（Mac・Windows）。空き容量 10GB 以上。スマホでは動きません', 'Claude のデスクトップアプリの「Code」（Claude の有料プランで使えます。ChatGPT などのチャットでは動きません）', 'Udemy の講師アカウント（有料で売るには、Udemy の「プレミアム講師」の申請が要ります。ご本人の手続きです）', '声は3つから：AI の既製の声（Google AI Studio の鍵。無料の範囲で使えます）／自分で録音（パソコンのマイクで可）／自分の声のクローン（ElevenLabs の有料プラン）', '届けたい人の実際の声（相談やセミナーで聞いた質問・勘違いのメモ）'],
  ok=['教えられることはあるのに、講座の形にできていない', 'Udemy で講座を出してみたい（または、出したけれど2本目が止まっている）', '顔出しなしで、声と図解で伝えたい', 'Claude のアプリに、ひと言送るくらいならできる'],
  ng=['自分が映る、撮影した講座を作りたい', '講座の中身を、全部 AI に考えてほしい（あなたの実例と、届けたい人の声が材料です）', 'Udemy の登録や審査の提出まで、代わりにやってほしい', 'スマホだけで作りたい'],
  price_note='税込・買い切り・何講座でも作れます',
  cta_note='買い切り・何講座でも作れます',
  faq=[('月額はかかりますか？', '本キットの月額はかかりません。Claude の有料プランと、選んだ声のサービスの利用料は、お客さまのご契約です（購入欄に目安を載せています）。Udemy に講座を出すのは無料で、売れたときに Udemy の決まった割合が差し引かれます。'),
       ('声のお金は、どのくらいかかりますか？', 'AI の既製の声（Google）は、無料の範囲で使えます（1日の回数に上限があるので、全10話の声は数日に分けることがあります）。自分で録音すれば0円です。自分の声のクローン（ElevenLabs）は有料プランが要り、約50分の講座1本で 15,000 クレジットほどです。作る前に必ず文字数が出て、OK するまで作りません。'),
       ('Udemy の審査に、必ず通りますか？', 'お約束はできません。キットは、作り手が実際に差し戻されたこと・指摘されたことと、Udemy の決まり（講義5本以上・合計30分以上など）を、出す前に点検します。差し戻されたときは、指摘の文を AI に貼れば、そこだけ直して点検し直します。'),
       ('講座の中身も、AI が考えますか？', '構成と台本の案は AI が作りますが、材料はあなたの実例と、届けたい人の実際の声です。あなたが話していない経歴・実績・数字・体験談は書かないように決めています。台本は、声を作る前にあなたが通しで読んで OK を出します。'),
       ('止まらない動画と、何がちがいますか？', '動画を作る道具は同じものです。止まらない講座は、そこに「講座の企画・全話の進み具合・台本の確認用ページ・Udemy に出す一式と審査の前の点検」の手順と道具を足し、講座1本を最後まで通せるようにしたものです。YouTube 向けの1本ずつの動画なら、止まらない動画が向いています。'),
       ('Udemy 以外でも使えますか？', 'できた動画（mp4）は、ご自身のサイトや講座の場所でもお使いいただけます。登録シートと点検は Udemy 向けです。'),
       ('パソコンが苦手でも使えますか？', 'Claude のアプリに指示文を貼れば、AI が1つずつ進めます。道具はキットのフォルダの中に入るので、パソコンのパスワードは要りません。止まったときは、キットが点検して直し方を出し、AI がそのとおりに直します。お客さまにお願いするのは、鍵を貼る・マイクを許可する・料金の確認・Udemy の画面の操作など、ご本人にしかできないことだけです。'),
       ('会社で使えますか？', '動画の書き出しに Remotion という道具を使います。個人・従業員3名以下の会社は無料で使えます。従業員4名以上の会社でお使いの場合は、Remotion の会社向けライセンス（有料）が別に必要です。'),
       ('使い方を質問できますか？', 'つまずいたら、受け取りページの「AI に相談」か、公式LINE「しのみほ」に「相談」と送ってください。止まった画面のスクショを送ると、AI がこのキットの手順書をもとに、次にすることをお答えします。AI で解決しないときは、お支払いから30日以内なら、担当の者がトークでお返事します（作成代行・設定代行・Udemy の登録代行は付いていません）。'),
       ('返金はできますか？', 'デジタル商品のため、専用リンクをお送りしたあとの返金はできません。')],
  t_content=['本キットは、お客さまご自身の AI（Claude のデスクトップアプリの Code）に、Udemy の動画講座の企画・台本・動画づくりと、Udemy に出す資料づくり・点検を進めさせるための指示書（ウェブページ）と、台本から音声と動画を作り、Udemy に出す一式を作って点検するプログラム一式（お客さまのパソコンに保存して使うもの）です。',
             'お渡しは、お客さま専用のリンク（プロンプトライブラリー）をメールでお送りし、そのページからプログラム一式を保存していただく方法で行います。',
             '本キットは「作り方」と「道具」をお渡しするものであり、当社が設定を代行すること、講座の企画・台本・音声・動画を作ること、Udemy への登録・審査の提出を行うことは含みません。Udemy の審査に通ること、講座が売れることを保証するものではありません。当社は台本・音声・動画・鍵を受け取りません。',
             '講座の数・本数・長さの上限なく、何度でもお使いいただけます。指示書とプログラムの追加・修正（更新）は、同じリンクでご覧いただけます。保存済みのプログラムは自動では更新されません。新しい版は、同じリンクから保存し直してお使いいただけます。'],
  t_need=['パソコン、AI（Claude のデスクトップアプリ）、選んだ声のサービス（Google AI Studio・ElevenLabs）、Udemy の講師アカウントは、お客さまご自身でご用意・ご契約ください。その利用料と手続きは、お客さまのご負担です。',
          '声のクローンに使えるのは、お客さまご自身の声、または本人から書面で同意を得た声だけです。他人の声を同意なくクローンすることはできません。',
          '声のサービスの鍵（API キー）は、お客さまご自身で管理してください。AI のチャットや他の人に渡さないでください。',
          '本キットは、動画の書き出しに Remotion（Remotion AG のソフトウェア）を使います。個人・従業員3名以下の会社・非営利団体は無料で使えます。従業員4名以上の会社でお使いの場合は、Remotion の会社向けライセンスを、お客さまご自身でご契約ください。',
          '作った講座の内容は、お客さまの責任で確認し、Udemy の規約・講師向けの決まりと法令（著作権法・景品表示法など）を守ってください。AI で作った音声・台本であることは、Udemy の決まりに沿って表示してください。'],
  cost=[('Claude（デスクトップアプリの Code）', '月20ドル・約3,000円＋税〜（Claude の有料プランが必要です）'), ('声（どれか1つ）：AI の既製の声（Google）', '0円〜（無料の範囲。有料の設定でも、約50分の講座1本で数十円〜百円ほど）'), ('声：自分で録音', '0円'), ('声：自分の声のクローン（ElevenLabs）', '月6ドル前後・約1,000円〜（有料プランが必要です。約50分の講座1本で 15,000 クレジットほど）'), ('Udemy', '講座を出すのは0円（売れたときに Udemy の決まった割合が差し引かれます）')],
  t_extra_cost='インターネット接続の通信料。AI（Claude）の利用料・声のサービス（Google・ElevenLabs）の利用料（いずれもお客さまのご契約。購入ページに目安を表示）。Udemy で売れたときに差し引かれる手数料。従業員4名以上の会社でお使いの場合の Remotion の会社向けライセンス料',
  t_env='パソコン（Mac：Apple シリコン／Intel、Windows 10・11）・空き容量 10GB 以上、Claude のデスクトップアプリ（Code）、インターネット、Udemy の講師アカウント。声を AI で作る場合は Google AI Studio か ElevenLabs のアカウント',
  t_free='ご自身の講座を作り、Udemy などで販売するために使うことは自由です（作った台本・音声・動画・画像と、その売上は、お客さまのものです）。',
  t_liab='本キットをもとに作った講座の内容と、その利用の結果（審査の結果、売上、声のサービス・AI・Udemy の仕様変更・料金改定・障害、アカウントの停止、声や第三者との権利の問題などを含む）について、当社は責任を負いません。',
  thanks_first='メールのリンクを開いて、「はじめかたを開く」から始めてください。パソコンで開くのがおすすめです。',
)

# 止まらない3点セット（2026-11-13 社長「チャートを買うような流れに…3個セットとかでも」→「その3点で作る」）。
#   申込の口は line-worker の KITS.set3（KIT_SET3_AMOUNT）。渡すのはプロンプトライブラリーのコース set3（配信・動画のページ＋おまけ114、道具は /tools/set3.html）。
#   ばらの合計は、いまそれぞれ買える値段（投稿 買い切り 50,000・配信 39,800・動画 39,800）。どれかの値段を変えたら SET3_PARTS と price_note を直す（景表法：実際に売っている値段とだけ比べる）
SET3_PARTS = [('止まらない投稿', '買い切りプラン', 50000, '/post/', '/assets/shien/post.jpg', '#E1306C', 'インスタ・Threads に、月1回話すだけで投稿が出る'),
              ('止まらない配信', '買い切り', 39800, '/kit/line/', '/assets/shien/kit-line.jpg', '#12A150', 'LINE の配信を1か月分作って、書いた日時に届ける'),
              ('止まらない動画', '買い切り', 39800, '/kit/douga/', '/assets/shien/kit-douga.jpg', '#6A4BC4', '話したいことから、声と図解アニメの動画を作る')]
SET3_SUM = sum(p[2] for p in SET3_PARTS)
KITS['set3'] = dict(
  name='止まらない3点セット',
  kind='投稿・配信・動画をまとめて',
  title='止まらない3点セット｜インスタの投稿・LINE の配信・動画を、1本のネタから',
  desc='止まらない投稿・止まらない配信・止まらない動画の3つをまとめて。設定が1回で済む分、ばらで買うより安く。おまけは「1本のネタから、投稿・配信・動画を全部出す」手順。買い切り・回数無制限。',
  terms_version='2026-11-13',
  h1='投稿も、配信も、動画も。<br><span class="mk">1本のネタから</span><br>止まらない。',
  sub='インスタ・LINE・動画の3つを、まとめて。<br>月に1回話したことが、3つの場所に出ていきます。',
  visual='<div class="set3v">' + ''.join(f'<a href="{u}" target="_blank" rel="noopener" style="border-color:{c}"><img src="{img}" alt="{n}のページ" width="780" height="585" loading="lazy"><i><b style="color:{c}">{n}</b><span>{d}</span></i></a>' for n, _, _, u, img, c, d in SET3_PARTS) + '</div>',
  what=[f'<b>{n}</b>（{pl} {y:,}円）' for n, pl, y, *_ in SET3_PARTS]
       + [f'<b>3つまとめて 99,800円</b>（ばらで買うと合計 {SET3_SUM:,}円・いずれも税込）',
          '<b>おまけ</b>：1本のネタから、投稿・配信・動画を全部出す手順'],
  pains_h='発信、<br>こうなっていませんか。',
  pains=['インスタ・LINE・動画で、毎回ちがうネタを考えている', 'どれか1つを頑張ると、ほかが止まる', '同じ話を、媒体ごとに書き直している', 'ツールを1つずつ調べて、設定で疲れる'],
  big='ネタは月に1本。<br><span class="mk">出す場所は、3つ。</span>',
  steps_h='設定は1回。<br>あとは、月に1回話すだけ。',
  steps=[('3つの道具を受け取る', 'メールで届く専用リンクから、止まらない投稿の手順書・配信のスプレッドシート・動画のキットを受け取ります。'),
         ('それぞれ、あなたの AI に案内してもらう', 'どれも、指示文を AI に貼ると1つずつ案内してくれます。迷ったら「投稿 → 配信 → 動画」の順に。'),
         ('毎月、ネタを1本だけ話す', 'おまけの指示文で、今月伝えたいことを AI に話すと、投稿の答え・配信の材料・動画のメモが1枚にまとまります。'),
         ('3つの場所に出ていく', 'インスタと Threads は決まった日時に投稿、LINE は書いた日時に配信、動画は台本・声・図解までできあがります。')],
  media_tag='セットの中身',
  media_h='3つと、<br>おまけ1つ。',
  media=[(f'{n}', f'{d}（単品 {pl} {y:,}円）') for n, pl, y, _, _, _, d in SET3_PARTS] + [('おまけ', '1本のネタから、投稿・配信・動画を全部出す手順（このセットだけ）')],
  media_note=f'ばらで買うと合計 {SET3_SUM:,}円（税込）。3つまとめると、設定が1回で済む分、99,800円（税込）です。',
  extra_h='1つずつ買っても、あとから足せます。',
  extra='まず1つから試したい方は、それぞれのページから単品でお求めいただけます。すでに1つお持ちの方のセットへの切り替えは、いまは受け付けていません。',
  need=['パソコン（最初の設定のとき。動画はパソコンで作ります）', 'Google アカウント・インスタ（プロアカウント）・Buffer（無料）・LINE 公式アカウント', 'AI：Claude がいちばん確実です（動画は Claude のデスクトップアプリの Code を使います）', '声のサービス（動画の声を AI で作る場合。自分で録音するなら不要）'],
  ok=['インスタ・LINE・動画の発信を、ひとりで続けたい', '話すことはあるのに、書く・作る時間がない', 'AI に貼って進めることに、抵抗がない', '外部サービスの利用料（下の目安）を、自分で払える'],
  ng=['どれか1つしか使う予定がない（単品の方が安く済みます）', '設定も作成も、誰かに代わりにやってほしい', 'パソコンを一度も使わずに始めたい'],
  price_note=f'税込・買い切り・3つとも何回でも（ばらで買うと合計 {SET3_SUM:,}円）',
  cta_note=f'3つまとめて 99,800円（ばらで {SET3_SUM:,}円）・買い切り',
  cost=[('LINE 公式アカウント', '0円（無料プランは月200通まで）。超えると有料プラン（月5,000円＋税〜）'),
        ('Buffer・インスタ・Threads', '0円（無料の範囲で動きます）'),
        ('AI（Claude）', '月20ドル・約3,000円＋税〜（動画を作るには Claude の有料プランが必要です。投稿・配信は無料の範囲でも作れます）'),
        ('動画の声（どれか1つ）', 'AI の既製の声（Google）0円〜／自分で録音 0円／自分の声のクローン（ElevenLabs）月6ドル前後・約1,000円〜')],
  faq=[('ばらで買うのと、何がちがいますか？', f'中身は、止まらない投稿（買い切りプラン）・止まらない配信・止まらない動画と同じです。そこに、おまけの「1本のネタから、投稿・配信・動画を全部出す」手順が付きます。ばらの合計 {SET3_SUM:,}円が、3つまとめると 99,800円です（いずれも税込）。'),
       ('月額はかかりますか？', 'セットの月額はかかりません。LINE 公式アカウントの有料プラン・AI の有料プラン・声のサービスは、使う量に応じてお客さまのご契約でかかります（購入欄に目安を載せています）。'),
       ('3つ全部、すぐに設定しないといけませんか？', 'いいえ。1つずつ、好きな順に始められます。専用リンクはずっと使えます。'),
       ('止まらない投稿の「直し」は付きますか？', '買い切りプランと同じく、お支払いから3か月の間にインスタや Buffer の仕様が変わって投稿できなくなったときは、直した版を追加の料金なしでお渡しします。'),
       ('すでに1つ持っています。差額でセットにできますか？', 'いまは受け付けていません。足りない分は、単品でお求めください。'),
       ('使い方を質問できますか？', 'つまずいたら、公式LINE「しのみほ」に「相談」と送ってください。止まった画面のスクショを送ると、AI が手順書をもとに次にすることをお答えします。AI で解決しないときは、お支払いから30日以内なら、担当の者がトークでお返事します（作成代行・設定代行は付いていません）。'),
       ('返金はできますか？', 'デジタル商品のため、専用リンクをお送りしたあとの返金はできません。')],
  t_extra_cost='インターネット接続の通信料。LINE 公式アカウントの料金・AI（Claude・ChatGPT など）の利用料・声のサービス（Google・ElevenLabs）の利用料（いずれもお客さまのご契約。購入ページに目安を表示）。従業員4名以上の会社で動画をお作りの場合の Remotion の会社向けライセンス料',
  t_env='パソコン（Mac・Windows）、Google アカウント、インスタ（プロアカウント）と Buffer、LINE 公式アカウント、AI（動画は Claude のデスクトップアプリの Code）、インターネット',
  t_content=['本セットは、当社が販売する「止まらない投稿」（買い切りプラン）・「止まらない配信」・「止まらない動画」の3つと、おまけの指示書「1本のネタから、投稿・配信・動画を全部出す」をまとめたものです。',
             'お渡しは、お客さま専用のリンク（プロンプトライブラリー）をメールでお送りする方法で行います。止まらない投稿は、そのリンクから公開の手順書をご案内します。',
             '3つそれぞれの内容・使い方・お客さまにご用意いただくものは、各商品のご利用規約（止まらない投稿 https://remenow.tokyo/post/terms/ ・止まらない配信 https://remenow.tokyo/kit/line/terms/ ・止まらない動画 https://remenow.tokyo/kit/douga/terms/ ）の定めによります。この規約と各商品の規約が異なるときは、この規約が優先します。',
             '止まらない投稿は、買い切りプランと同じく、お支払いから3か月の間にインスタや Buffer の仕様が変わって投稿できなくなったときは、直した版を追加の料金なしでお渡しします。',
             '本セットは「作り方」と「仕組み」をお渡しするものであり、当社が設定を代行すること、投稿・配信文・台本・音声・動画を作ること、投稿や配信を行うことは含みません。',
             '本セットは3つまとめての販売です。一部だけの返品・返金、すでにお持ちの商品との差額での切り替えはお受けしていません。'],
  t_need=['パソコン、Google アカウント、インスタ・Threads・Buffer、LINE 公式アカウント、AI、声のサービスのアカウントは、お客さまご自身でご用意・ご契約ください。その利用料は、お客さまのご負担です。',
          'トークン・API キー・鍵は、お客さまご自身で管理してください。AI のチャットや他の人に渡さないでください。',
          '声のクローンに使えるのは、お客さまご自身の声、または本人から書面で同意を得た声だけです。',
          '投稿・配信・動画の内容は、お客さまの責任で確認し、各プラットフォームの規約と法令（特定商取引法・景品表示法・著作権法など）を守ってください。'],
  t_free='ご自身の事業の発信のために作り、使うことは自由です（作った投稿・配信文・動画は、お客さまのものです）。',
  t_liab='本セットをもとに作った投稿・配信文・動画の内容と、その利用の結果（集客の成果、外部サービスの仕様変更、第三者との権利の問題などを含む）について、当社は責任を負いません。',
  buy_label='セットを買う',
  thanks_first='メールのリンクを開いて、「3つの道具を受け取る」から始めてください。パソコンで開くのがおすすめです。',
)
SET3_CSS = '''<style>
.set3v{display:grid;grid-template-columns:repeat(3,1fr);gap:10px;margin-top:22px}
.set3v a{display:flex;flex-direction:column;background:#fff;border:3px solid;border-radius:14px;overflow:hidden;text-decoration:none;color:var(--ink);box-shadow:3px 3px 0 var(--ink)}
.set3v img{display:block;width:100%;height:auto;aspect-ratio:4/3;object-fit:cover;object-position:top}
.set3v i{font-style:normal;display:block;padding:8px 10px 10px}
.set3v b{display:block;font-weight:900;font-size:15px;line-height:1.4}.set3v span{display:block;font-size:12.5px;color:var(--ink-soft);line-height:1.6;margin-top:2px}
@media (max-width:600px){.set3v{grid-template-columns:1fr}.set3v a{flex-direction:row;align-items:center}.set3v img{width:40%;flex:none;border-right:2px solid var(--ink)}}
</style>'''
KITS['set3']['visual'] = SET3_CSS + KITS['set3']['visual']

def theme(k):
    t = KITS[k].get('theme')
    return '<style>:root{' + ';'.join(f'--{a}:{b}' for a, b in t.items()) + '}</style>' if t else ''

def head(k, title, desc, path, index=True):
    robots = '' if index else '<meta name="robots" content="noindex, nofollow">\n'
    url = f'https://remenow.tokyo/kit/{k}/{path}'
    return f'''<!DOCTYPE html>
<html lang="ja">
<head>
<script async src="https://www.googletagmanager.com/gtag/js?id=G-EQ9HFMXHJV"></script>
<script>window.dataLayer=window.dataLayer||[];function gtag(){{dataLayer.push(arguments);}}gtag('js',new Date());gtag('config','G-EQ9HFMXHJV');</script>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
{robots}<meta name="format-detection" content="telephone=no">
<title>{e(title)}</title>
<meta name="description" content="{e(desc)}">
<link rel="canonical" href="{url}">
<meta property="og:type" content="website"><meta property="og:url" content="{url}">
<meta property="og:title" content="{e(title)}"><meta property="og:description" content="{e(desc)}">
<meta property="og:image" content="https://remenow.tokyo/ogp.jpg"><meta property="og:locale" content="ja_JP"><meta name="twitter:card" content="summary_large_image">
<link rel="icon" type="image/png" href="/favicon.png">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Zen+Maru+Gothic:wght@500;700;900&display=swap" rel="stylesheet">
{STYLE}{theme(k)}
</head>
<body>
'''

def foot(k):
    return f'''<footer><div class="wrap">
  <p>© <a href="https://remenow.tokyo/">株式会社リミー</a></p>{('<p>' + e(KITS[k]['foot_note']) + '</p>') if KITS[k].get('foot_note') else ''}
  <p><a href="/kit/{k}/terms/">ご利用規約・特定商取引法に基づく表記</a><a href="/privacy.html">プライバシーポリシー</a><a href="/contact.html">お問い合わせ</a><a href="/shien.html">個人事業のご支援</a></p>
</div></footer>
</body>
</html>
'''

# 2026-11-17 社長「各商品の LP からの申し込みの時に、共通の申込書が開くべき」。
#   カード（一括だけ。2026-12-03 社長「キットの分割は辞めたい。カード会社の分割に頼って欲しい」）は共通の申込書 /kit/bunkatsu-r4m8t/?item=<商品>。紹介番号は /kit/ref.js が引き継ぐ。
#   銀行振込はこのページの中（たたんだ欄）に残す。入門講座は 12/3 の発売まで今のまま（値段が入るまで申込書に出ないため）。
#   値段が入っていない商品（名刺帳など販売前）は、ページを開いたときに申し込むボタンを購入欄（準備中）へ戻す。販売が始まれば自動で申込書へ。
FORM = '/kit/bunkatsu-r4m8t/'
uses_form = lambda k, c: k != 'nyumon' and not c.get('plans')
form_url = lambda k, c: f'{FORM}?item={k}' if uses_form(k, c) else '#buy'
def form_box(k, c):
    if not uses_form(k, c): return ''
    return (f'<div class="buy" style="text-align:center"><p class="price tbd" id="price2">ただいま準備中です</p>'
            f'<p class="refwho" data-ref-who hidden></p>'
            f'<a class="btn" id="formBtn" href="{form_url(k, c)}" hidden>申込書を開く →</a>'
            f'<p class="btn-note" style="margin-top:12px">クレジットカードの一括払いです。分割払い・リボ払いをご希望の方は、お使いのカード会社のサービスをご利用ください。お支払いのあと、すぐにメールでお届けします。</p></div>')

def cost_html(c):
    """購入欄の「毎月かかる費用の目安」。キット代とは別にかかる外部サービスの料金（2026-11-13 社長指示）。"""
    if not c.get('cost'):
        return ''
    rows = ''.join(f'<tr><th>{e(a)}</th><td>{e(b)}</td></tr>' for a, b in c['cost'])
    return f'''<div class="cost"><p class="cost-h">キット代とは別に、毎月かかる費用の目安</p>
      <table>{rows}</table>
      <p class="cost-n">これらは、お客さまが各社と結ぶご契約の料金です（リミーへのお支払いではありません）。基本的に有料のサービスを使うので、<b>ご留意ください</b>。金額は2026年11月時点の目安で、各社が変えることがあります。</p></div>'''


def lp(k, c):
    li = lambda xs: ''.join(f'<li>{x}</li>' for x in xs)
    sarts = c.get('steps_art') or [''] * len(c['steps'])
    steps = ''.join(f'<div class="step"><b>{e(t)}</b><p>{e(d)}</p><div class="sart">{a}</div></div>' if a else f'<div class="step"><b>{e(t)}</b><p>{e(d)}</p></div>' for a, (t, d) in zip(sarts, c['steps']))
    arts = c.get('media_art') or [''] * len(c['media'])
    media = ''.join(f'<div>{a}<b>{e(n)}</b><span>{e(d)}</span></div>' for a, (n, d) in zip(arts, c['media']))
    media_note = f'<p class="note">{e(c["media_note"])}</p>' if c.get('media_note') else ''
    faq = ''.join(f'<dt>{e(q)}</dt><dd>{e(a)}</dd>' for q, a in c['faq'])
    buy_html = f'''<section class="white" id="buy"><div class="wrap">
  <span class="tag">お申込み</span>
  <h2 class="h2">{e(c['name'])}</h2>
  {form_box(k, c)}
  {'<details class="bankbox"><summary>銀行振込で申し込む方はこちら</summary>' if uses_form(k, c) else ''}
  <form class="buy" id="buyForm" novalidate>
    <p class="price tbd" id="price"{' hidden' if uses_form(k, c) else ''}>ただいま準備中です</p>
    <p class="refwho" data-ref-who hidden></p>
    <label>お名前<input type="text" name="name" autocomplete="name" required></label>
    <label>メールアドレス<span style="display:block;font-weight:500;font-size:12.5px;color:var(--ink-soft)">あなた専用のリンクを、このアドレスにお送りします</span><input type="email" name="email" autocomplete="email" required></label>
    <fieldset class="payway"><legend>お支払い方法</legend>
      <label{' hidden' if uses_form(k, c) else ''}><input type="radio" name="pay" value="card"{'' if uses_form(k, c) else ' checked'}><span><b>クレジットカード</b>　お支払いのあと、すぐに届きます</span></label>
      <label><input type="radio" name="pay" value="bank"{' checked' if uses_form(k, c) else ''}><span><b>銀行振込</b>　振込先をメールでお送りします。7日以内にお振込みください（手数料はご負担ください）。入金の確認後に届きます（通常1〜2営業日ほど）</span></label>
    </fieldset>
    <label id="kanaRow"{'' if uses_form(k, c) else ' hidden'}>ふりがな<span style="display:block;font-weight:500;font-size:12.5px;color:var(--ink-soft)">振込名義と同じカタカナで。入金の確認に使います</span><input type="text" name="kana" autocomplete="off"></label>
    <label data-ref-row>ご紹介者<span style="display:block;font-weight:500;font-size:12.5px;color:var(--ink-soft)">ご紹介でお知りになった方は、その方を選んでください（任意）</span><input type="text" name="referrer" autocomplete="off"></label>
    <input class="hp" type="text" name="website" tabindex="-1" autocomplete="off">
    {cost_html(c)}
    <label class="agree"><input type="checkbox" id="ag"><span><a href="/kit/{k}/terms/" target="_blank" rel="noopener">ご利用規約（{c['terms_version']} 版）</a>を読み、同意します。デジタル商品のため、お届け後の返金はできません。</span></label>
    <label class="agree"><input type="checkbox" id="ag2"><span>キット代とは別に、上の外部サービスの利用料が、私の契約でかかることを理解しました（料金は各社が変えることがあります）。</span></label>
    <div style="margin-top:20px"><button class="btn" id="buyBtn" type="submit" disabled>準備中</button></div>
    <p class="err" id="err"></p>
    <p class="btn-note">{'銀行振込は、入金の確認後にお届けします。' if uses_form(k, c) else 'カードは Stripe の画面でお支払いいただき、すぐにメールでお届けします。銀行振込は入金の確認後にお届けします。'}</p>
  </form>{'</details>' if uses_form(k, c) else ''}{('<p class="btn-note" style="margin-top:18px;padding:12px 14px;border:2px dashed var(--ink);border-radius:12px;background:#fff">インスタの投稿・LINE の配信・動画をまとめて始めるなら、<a href="/kit/set3/"><b>止まらない3点セット</b></a>（投稿・配信・動画で 99,800円・税込）もあります。</p>') if k in ('line', 'douga') else ''}
</div></section>

'''
    script_html = ''
    if not c.get('plans'):
        script_html = f'''<script>
(function(){{
  var API = "{API}/{k}";
  var btn = document.getElementById('buyBtn'), err = document.getElementById('err');
  var form = document.getElementById('buyForm');
  var isBank = function(){{ return form.pay.value === 'bank'; }};
  var label = function(){{ return isBank() ? '銀行振込で申し込む →' : '{c.get('buy_label', 'キットを買う')}（カード払い）→'; }};
  form.querySelectorAll('input[name=pay]').forEach(function(x){{ x.addEventListener('change', function(){{
    document.getElementById('kanaRow').hidden = !isBank();
    if (!btn.disabled) btn.textContent = label();
  }}); }});
  fetch(API + '/info').then(function(r){{ return r.json(); }}).then(function(d){{
    if (!d.open || !d.amount) {{ document.querySelectorAll('a[href*="/kit/bunkatsu-r4m8t/"]').forEach(function(a){{ a.href = '#buy'; }}); return; }}
    var fb = document.getElementById('formBtn'); if (fb) fb.hidden = false;
    var p = document.getElementById('price2') || document.getElementById('price'); p.classList.remove('tbd');
    p.innerHTML = d.amount.toLocaleString('ja-JP') + '円<small>{c['price_note']}</small>';
    btn.disabled = false; btn.textContent = label();
  }}).catch(function(){{}});
  document.getElementById('buyForm').addEventListener('submit', function(ev){{
    ev.preventDefault(); err.textContent = '';
    var f = ev.target;
    if (!document.getElementById('ag').checked) {{ err.textContent = 'ご利用規約への同意にチェックを入れてください'; return; }}
    if (!document.getElementById('ag2').checked) {{ err.textContent = '外部サービスの利用料についての確認にチェックを入れてください'; return; }}
    if (isBank() && !f.kana.value.trim()) {{ err.textContent = 'ふりがなを入力してください'; return; }}
    btn.disabled = true; btn.textContent = isBank() ? '受け付けています…' : 'お支払い画面を開いています…';
    var src = ''; try {{ src = new URLSearchParams(location.search).get('utm_source') || ''; }} catch(_) {{}}
    fetch(API + '/buy', {{ method: 'POST', headers: {{ 'Content-Type': 'application/json' }},
      body: JSON.stringify({{ name: f.name.value, kana: f.kana.value, email: f.email.value, pay: f.pay.value, agree: true, agreeCost: true, website: f.website.value, src: src, ref: (window.remeRef ? window.remeRef() : ''), referrer: f.referrer.value }}) }})
      .then(function(r){{ return r.json(); }})
      .then(function(d){{
        if (d.bank) {{ location.href = 'thanks/?bank=1&id=' + encodeURIComponent(d.id); return; }}
        if (d.checkoutUrl) {{ location.href = d.checkoutUrl; return; }}
        err.textContent = d.error || 'うまく送れませんでした。もう一度お試しください。'; btn.disabled = false; btn.textContent = label();
      }})
      .catch(function(){{ err.textContent = '通信できませんでした。もう一度お試しください。'; btn.disabled = false; btn.textContent = label(); }});
  }});
}})();
</script>
'''
    if c.get('plans'):
        cards = ''.join(f'''<div class="pcard{' main' if x.get('main') else ''}"><p class="n">{e(x['name'])}</p><p class="l">{e(x['lead'])}</p><ul>{li([e(i) for i in x['items']])}</ul><p class="yen">{x['price']}円<small>税込</small></p><a class="btn" href="{FORM + '?item=' + x['form'] if x.get('form') else x['url']}" {'' if x.get('form') else 'target="_blank" '}rel="noopener">{e(x['btn'])} →</a></div>''' for x in c['plans'])
        buy_html = f'''<section class="white" id="buy"><div class="wrap">
  <span class="tag">お申込み</span>
  <h2 class="h2">2つから選べます</h2>
  <div class="pcards">{cards}</div>
  <p class="btn-note">{e(c['buy_note'])}お申込みをもって<a href="/kit/{k}/terms/" target="_blank" rel="noopener">ご利用規約（{c['terms_version']} 版）</a>に同意いただいたものとします。デジタル商品のため、お渡し後の返金はできません。</p>
  <p class="btn-note">{e(c['plans_after'])}</p>
</div></section>'''
        # 紹介元（?ref= か ?utm_source=）を Stripe の決済に印として渡す
        # 紹介元（?ref= か ?utm_source=）を Stripe の決済に印として渡すのは /kit/ref.js（2026-11-16 から。全商品の販売パートナー）
        script_html = ''
    body = f'''<section class="hero"><div class="wrap">
  <span class="badge"><i>★</i><span><small>{e(c['kind'])}</small>{e(c['name'])}</span></span>
  <h1>{c['h1']}</h1>
  <p class="sub">{c['sub']}</p>
  {c.get('visual', '')}
  <ul class="what">{li(c['what'])}</ul>
  <div class="cta"><a class="btn" href="{form_url(k, c)}">申し込む {'→' if uses_form(k, c) else '↓'}</a><p class="btn-note">{c.get('cta_note', '買い切り・何回でも使えます')}</p></div>
</div></section>

<section class="white"><div class="wrap">
  <span class="tag">あるある</span>
  <h2 class="h2">{c.get('pains_h', '告知のたびに、<br>こうなっていませんか。')}</h2>
  {('<div class="pic" style="background:#DEE6F7">' + c['pains_art'] + '</div>') if c.get('pains_art') else ''}
  <ul class="todo">{li(c['pains'])}</ul>
  <p class="big">{c['big']}</p>
</div></section>

<section><div class="wrap">
  <span class="tag">使い方</span>
  <h2 class="h2">{c.get('steps_h', 'あなたの AI に、<br>貼るだけ。')}</h2>
  {c.get('steps_video', '')}
  <div class="steps">{steps}</div>
</div></section>

<section class="white"><div class="wrap">
  <span class="tag">{c.get('media_tag', '作れるもの')}</span>
  <h2 class="h2">{c.get('media_h', '媒体ごとの、<br>正しいサイズで。')}</h2>
  <div class="media">{media}</div>
  {media_note}
  <h3 class="h2" style="font-size:22px;margin-top:34px">{e(c['extra_h'])}</h3>
  <p class="lead">{e(c['extra'])}</p>
</div></section>

<section><div class="wrap">
  <span class="tag">いちおう、確認</span>
  <h2 class="h2">用意するもの</h2>
  <ul class="box">{li([e(x) for x in c['need']])}</ul>
  <div class="fit">
    <div class="ok"><p class="h">向いています</p><ul>{li([e(x) for x in c['ok']])}</ul></div>
    <div class="ng"><p class="h">向いていません</p><ul>{li([e(x) for x in c['ng']])}</ul></div>
  </div>
  {c.get('sample_html','')}
</div></section>

{buy_html}

<section><div class="wrap">
  <span class="tag">よくある質問</span>
  <dl class="faq">{faq}</dl>
  <div class="cta"><a class="btn" href="{form_url(k, c)}">申し込む {'→' if uses_form(k, c) else '↑'}</a><p class="btn-note">まだ早いかも、という方は <a href="{LINE_URL}" target="_blank" rel="noopener">公式LINEでつながっておく</a></p></div>
</div></section>
<script src="/kit/ref.js"></script>
{script_html}'''
    return head(k, c['title'], c['desc'], '') + body + foot(k)

def terms(k, c):
    ol = lambda xs: '<ol>' + ''.join(f'<li>{e(x)}</li>' for x in xs) + '</ol>'
    rows = [('販売事業者', '株式会社リミー'), ('代表者', '代表取締役 四戸美穂'), ('所在地', '〒170-0013 東京都豊島区東池袋2丁目62番8号 BIGオフィスプラザ池袋1206'),
            ('連絡先', 'miho.shinohe@remenow.com／<a href="/contact.html">お問い合わせフォーム</a>（通常2〜3営業日以内にご返答します）'),
            ('商品名', e(c['name'])), ('販売価格', '購入ページに表示（税込）'), ('商品代金以外の必要料金', e(c['t_extra_cost'])),
            ('支払方法', c.get('t_pay', 'クレジットカード（Stripe）／銀行振込（振込手数料はお客さまのご負担）')), ('支払時期', c.get('t_time', 'クレジットカードはご購入時に決済されます。銀行振込はお申込みから7日以内にお支払いください（期限を過ぎてご入金がない場合、お申込みを取り消すことがあります）')),
            ('引渡時期', c.get('t_deliver', 'クレジットカードは決済の完了後、ただちに専用リンクをメールでお送りします（通常数分以内。遅くとも翌日まで）。銀行振込は入金の確認後にお送りします（通常1〜2営業日ほど）')),
            ('返品・返金', c.get('t_refund', 'デジタル商品のため、専用リンクをお送りしたあとの返品・返金はできません（当社の都合でお渡しできない場合は全額返金）')),
            ('動作環境', e(c['t_env']))]
    table = '<table>' + ''.join(f'<tr><th>{a}</th><td>{b}</td></tr>' for a, b in rows) + '</table>'
    n = c['name']
    body = f'''<section class="doc"><div class="wrap">
  <span class="tag">{e(n)}</span>
  <h1>ご利用規約</h1>
  <p class="lead" style="margin-top:6px">{c['terms_version']} 版　／　株式会社リミー</p>
  <h2>第1条（この規約について）</h2>
  {ol([f'この規約は、株式会社リミー（以下「当社」）が販売する「{n}」（以下「本キット」）のご購入とご利用について定めます。', '購入ページで「同意します」にチェックしてお申込みいただいた時点で、この規約に同意いただいたものとします。同意の日時・版は、受付番号とともに当社が記録・保管します。'] + (['本キットを使うには、キット代とは別に、第3条の外部サービスの利用料がかかります。購入ページに毎月の費用の目安を示し、お客さまにそのことを理解した旨のチェックをいただきます。'] if c.get('cost') else []))}
  <h2>第2条（本キットの内容）</h2>
  {ol(c['t_content'])}
  <h2>第3条（お客さまにご用意いただくもの）</h2>
  {ol(c['t_need'])}
  <h2>第4条（サポート）</h2>
  {ol(['本キットの使い方のご質問は、当社の公式LINE「しのみほ」の AI サポート（トークで「相談」と送る）でお受けします。AI の回答は期間の定めなくご利用いただけます。AI で解決しない場合は、お支払いから30日以内に限り、当社の担当者がトークで回答します。回答は原則として1営業日以内に行います。', '作業の代行・設定の代行・結果の保証は付きません。', '専用リンクが届かない・開けないなど、お渡しに関するお問い合わせには対応します。'] if k in SODAN_KITS else ['本キットに個別のサポート（質問への回答・作業の代行・結果の保証）は付きません。', '専用リンクが届かない・開けないなど、お渡しに関するお問い合わせには対応します。'])}
  <h2>第5条（禁止事項）</h2>
  {ol(['専用リンク・指示書・道具を、第三者に共有・転載・販売・配布すること。', '本キットの内容をもとに、同種の商品を作って販売すること。', c.get('t_free', 'ご自身の事業の告知のために作り、使うことは自由です（作った告知文・画像・LP は、お客さまのものです）。')])}
  <h2>第6条（返品・返金）</h2>
  {ol(['本キットはデジタル商品のため、専用リンクをお送りしたあとの返品・返金はお受けできません。', '当社の都合で専用リンクをお渡しできない場合は、全額を返金します。'])}
  <h2>第7条（責任の範囲）</h2>
  {ol([c.get('t_liab', '本キットをもとに作った告知文・画像・LP の内容と、その利用の結果（集客の成果、外部サービスの仕様変更、第三者との権利の問題などを含む）について、当社は責任を負いません。'), '当社が責任を負う場合でも、その範囲は、お客さまが本キットに支払った金額を上限とします。ただし、当社の故意または重大な過失による場合はこの限りではありません。'])}
  <h2>第8条（規約の変更）</h2>
  {ol(['当社は、この規約を変更することがあります。変更後の規約は、このページに掲載した時点から効力を持ちます。ご購入時に同意いただいた版の内容は、記録として保管します。'])}
  <h2 id="tokushoho">特定商取引法に基づく表記</h2>
  {table}
  <p style="margin-top:26px"><a href="/kit/{k}/">← 購入ページに戻る</a></p>
</div></section>
'''
    return head(k, f'ご利用規約・特定商取引法に基づく表記｜{n}', f'{n}のご利用規約と、特定商取引法に基づく表記です。', 'terms/') + body + foot(k)

def sodan_box(k):
    if k not in SODAN_KITS:
        return ''
    return f'''<div style="margin:26px auto 0;max-width:560px;text-align:left;background:#fff;border:2px solid #06C755;border-radius:14px;padding:18px 20px">
  <p style="margin:0 0 6px;font-weight:700;font-size:16px">つまずいたら、LINE で「相談」</p>
  <p style="margin:0;font-size:15px;line-height:1.8">公式LINE「しのみほ」を友だち追加して、トークで<b>「相談」</b>と送ってください。止まった画面のスクショを送ると、AI がこのキットの手順書をもとに、次に押す場所をお答えします。AI で解決しないときは、お支払いから30日以内なら、担当の者がトークでお返事します。</p>
  <p style="margin:12px 0 0;text-align:center"><a href="{LINE_URL}" target="_blank" rel="noopener" style="display:inline-block;background:#06C755;color:#fff;font-weight:700;padding:12px 20px;border-radius:10px;text-decoration:none">公式LINE「しのみほ」を友だち追加する</a></p>
</div>'''


def thanks(k, c):
    body = f'''<section class="doc"><div class="wrap" style="text-align:center" id="bankdone" hidden>
  <span class="tag">{e(c['name'])}</span>
  <h1>銀行振込のお申込みを、<br>受け付けました。</h1>
  <p class="lead">ご入力のメールアドレスに、<b>振込先と金額</b>をお送りしました。7日以内にお振込みください。</p>
  <p class="lead" style="font-size:15px">入金を確認したら、<b>あなた専用のリンク</b>をメールでお送りします（通常1〜2営業日ほど）。振込先のメールが届かないときは、迷惑メールのフォルダもご確認のうえ、<a href="/contact.html">お問い合わせ</a>ください。</p>
</div>
<div class="wrap" style="text-align:center" id="carddone">
  <span class="tag">{e(c['name'])}</span>
  <h1>お買い上げ、<br>ありがとうございます。</h1>
  <p class="lead">ご入力のメールアドレスに、<b>あなた専用のリンク</b>をお送りしました。<br>{e(c['thanks_first'])}</p>
  <p class="lead" style="font-size:15px">数分たってもメールが届かないときは、迷惑メールのフォルダもご確認ください。それでも見当たらない場合は、<a href="/contact.html">お問い合わせ</a>から受付番号<b id="rid"></b>を添えてご連絡ください。</p>
  <p class="lead" style="font-size:14px">お支払いを途中でやめた場合は、メールは届きません。<a href="/kit/{k}/">購入ページ</a>からもう一度お進みください。</p>
{sodan_box(k)}</div></section>
<script>try{{var q=new URLSearchParams(location.search);if(q.get('bank')){{document.getElementById('bankdone').hidden=false;document.getElementById('carddone').hidden=true;}}var i=q.get('id');if(i)document.getElementById('rid').textContent='（'+i+'）';}}catch(_){{}}</script>
'''
    return head(k, f'お買い上げありがとうございます｜{c["name"]}', 'お買い上げありがとうございます。', 'thanks/', index=False) + body + foot(k)

if __name__ == '__main__':
    import sys
    for k, c in KITS.items():
        if len(sys.argv) > 1 and k not in sys.argv[1:]:
            continue  # 例：python3 _build/build_kits.py prompt
        for sub, fn in (('', lp), ('terms', terms)) + (() if c.get('no_thanks') else (('thanks', thanks),)):
            d = os.path.join(ROOT, 'kit', k, sub)
            os.makedirs(d, exist_ok=True)
            out = os.path.join(d, 'index.html')
            open(out, 'w', encoding='utf-8').write(fn(k, c))
            print('wrote', os.path.relpath(out, ROOT))
