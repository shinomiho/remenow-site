#!/usr/bin/env python3
"""お客さま専用ページ（to-C コンサル）を作って、Worker（shinomiho-line）に置く。2026-11-10〜

流れ（2026-11-10 社長決定）：契約成立でページの URL が自動で発行され、スターターキットの STEP 4 で届く
（そのあいだは「準備中」のページ）→ 初回の面談のあと、社長が事業戦略（または取り組むこと）と ToDo を練る →
下の CUSTOMERS に1件足して `python3 _build/build_okyaku.py` → ページが入り、毎週の記録の見張りが始まる。
面談のたびに中身を直して、もう一度実行する。URL は変わらない。

URL：https://shinomiho-line.remeops.workers.dev/p/<slug>（slug は契約成立のときに Worker が作る。/admin のカルテの「専用ページ」に出る）
毎週の記録は Worker に保存され、書かれると社長にメール。7日書かれていないと、お客さまと社長にお知らせ（line-worker/src/okyaku.js）。
記録の項目はお客さまごとに record_fields で決める。

使い方：python3 _build/build_okyaku.py [slug ...]   （slug を渡すとその人だけ。--dry で KV に置かずに _build/okyaku_out/ に書くだけ）
  中身を入れるだけでは、お客さまには知らせない・見張りも動かない（2026-11-10 社長「私が出してと言ったら出して」）。
  release_on（面談の日）を書いておくと、その日の朝8時に Worker が公開してご案内メールを1通送る（2026-11-10〜。社長「いきなりいろいろ送るといっぱいいっぱいになる」）。
  すぐ出すときは --release を付けて実行 → active になり、7日見張りが始まる。URL と合言葉のご案内は Claude が送る。
  合言葉は Worker の secret OKYAKU_PASS（ここには書かない）。ページは合言葉を入れないと開かない。
"""
import html, json, os, subprocess, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PROMPTS = os.path.expanduser('~/remenow-docs/ai-prompt-shu')
WORKER = os.path.expanduser('~/belong-diagnosis/reme-brand-2026-09/line-worker')
NS = 'c465a69867004591a6c58d541ddaf86a'  # Worker の KV（SENT）
OUT = os.path.join(ROOT, '_build', 'okyaku_out')

def prompt_body(fname):
    md = open(os.path.join(PROMPTS, os.path.expanduser(fname)), encoding='utf-8').read()  # ~/ から始まればそのファイル
    return md.split('---- ここから貼る ----', 1)[1].split('---- ここまで ----', 1)[0].strip()

E = html.escape

WEB_FIELDS = [
 ('作った本数（LP・バナー）', '例：LP 1本・バナー 3枚', False),
 ('1本にかかった時間', '例：LP 4時間', False), ('出品・集客でやったこと', '例：ココナラに出品・交流会1回', False),
 ('問い合わせ・受注の数', '例：問い合わせ2・受注1', False), ('売上（手取り）', '例：8,000円', False),
 ('うまくいったこと・困ったこと', '', True), ('来週変えること（1つ）', '', True),
]
WORK_FIELDS = [
 ('やったこと', '例：注文受け書3枚で名前付けを試した', False),
 ('できたこと・減った手間', '例：保管が1件5分→1分', False), ('つまずいたこと', '例：取引先名が読み取れない', False),
 ('相談したいこと', '', True), ('来週やること（1つ）', '', True),
]

CUSTOMERS = [
 {
  'slug': 'web-x00no', 'appId': '20261110-d8e5d28f',
  'name': 'エウリカ',
  'title': 'エウリカさんの、3か月の事業戦略',
  'updated': '2026-12-05',
  'course': '事業戦略＋仕組み化（3か月・全6回）　1回目済み',
  'next': '12月23日（水）10:00〜　2回目：1本目の LP を見ながら、作品集とココナラへの出品の準備',
  'goals': [('12月25日まで', 'AIで作れる', True), ('年末から', '集客を始める', False), ('3か月後（3月はじめ）', '月30万円', False), ('1年後', '月100万円', False)],
  'goal_note': '年末から集客を始めるには、12月25日までに「AIで、見本になるものを作れる」状態になっていることが前提です。最初の3週間は、勉強ではなく「作って出す」に時間を使います。',
  'first_title': '最初の面談（11/10）で話したこと',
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
  'strategy_title': '事業戦略：月30万円の組み合わせ',
  'combos': [
   ('A　バナー中心', 'バナー 1枚 5,000円 × 月20枚 ＋ 簡単なLP 5万円 × 4本', '30万円', 'はじめ（実績づくり）'),
   ('B　LP 中心', 'LP 10万円 × 2本 ＋ バナー 1万円 × 10枚', '30万円', '実績が3〜5件できたら'),
   ('C　LP＋月額', 'LP 10万円 × 2本 ＋ 更新・運用の月額 2万円 × 5件', '30万円', '1年後の月100万円につながる形'),
  ],
  'combo_note': '相場の目安（一般的な記事の数字）：バナー1枚 3,000〜10,000円ほど、フリーランスに頼む LP は1万〜30万円ほど。ココナラの実際の出品価格は、宿題で確かめます。ココナラは売上から手数料が引かれるので、手取りで計算し直します。',
  'think': [
   '<b>バナーより先に LP から</b>（12/5）。LP は需要が大きく、4〜5万円で頼まれやすい。月30万円も、バナー20枚より簡単な LP 4本の方が楽',
   '<b>最初は安めに出して、実績と声を集める</b>。実績に自信がつくまでは LP 1万円などで出し、「ご意見をください」とお願いする。商品は60〜70%の完成度で大丈夫。お客さまの声で80→90%と磨いていく',
   '<b>実績ができたら単価を上げる</b>。LP や「作ったあとの更新」で、件数を増やさずに売上を上げる',
   '<b>AIで速く作れること</b>が強み。1本にかかる時間を短くするほど、同じ値段でも割に合う',
   '1か月半やってみて、Web制作が合わなければ<b>向いているものに切り替える</b>',
  ],
  'plan': [
   ('1週目', '12/5〜12/11', 'Claude Code を使える状態にする（しのみほと一緒に）／下の指示文で、<b>自分の屋号の LP を1本</b>作ってみる', '自分の LP 1本（最初の見本）', '1人で最初から最後まで作れたか'),
   ('2週目', '12/12〜12/18', '架空のお客さま（例：カフェ・整体・教室）で、<b>LP 2本＋バナー5枚</b>を作る／1本にかかった時間を記録', '見本 LP 3本・バナー5枚', 'LP 1本を何時間で作れるか'),
   ('3週目', '12/19〜12/25', '見本を並べた<b>作品集ページ</b>を作る／ココナラに<b>バナーと LP の2つを出品</b>／交流会で配る自己紹介を用意', '作品集ページ・出品2つ・自己紹介', '出品できたか'),
   ('年末〜1月', '12/26〜1/31', '<b>集客を始める</b>：ココナラの出品を毎週見直す／年明けの交流会に出る／知り合いに「作っています」と伝える', '最初の受注', '問い合わせ・受注の数／1件の手取り'),
   ('2月前半', '〜2/15ごろ', '反応のよかった商品・伝え方に絞る／レビューをお願いする', 'レビュー・実績', 'どの商品が売れたか'),
   ('2月半ば', '見直しの日', None, None, None),
   ('2月後半〜3月はじめ', '3か月後', 'LP の単価を上げる／「作ったあとの更新」を月額で提案する', '<b>月30万円</b>', '月の売上（手取り）／続けられる量か'),
  ],
  'review_day': 'Web制作で続けるか、向いているものに切り替えるかを決める（集客を始めてから約1か月半）',
  'weekly': '①今週作ったもの・やったこと　②数字（作った本数・かかった時間・問い合わせ・受注・売上）　③来週変えること1つ',
  'judge': [
   ('受注がある', '続ける。売れた商品に絞り、単価を上げる'),
   ('問い合わせはあるが決まらない', '続ける。値段・見本・説明の言葉を直す（商品ではなく見せ方の問題）'),
   ('問い合わせがほとんど無い', '出す場所を変える（ココナラ以外・交流会の種類）か、<b>向いているものに切り替える</b>'),
   ('作るのがつらい・時間がかかりすぎる', '作り方（指示文）を直す。それでも合わなければ切り替える'),
  ],
  'homework': [
   'Claude Code を入れて、下の「指示文」で<b>自分の屋号の LP を1本</b>作る（聞かれることには、決めてあるペルソナで答える）',
   '月30万円を、上の A・B・C から<b>何を何個売って作るか</b>のイメージを作る',
   'できた LP やバナーがあれば、公式LINE で送る（売れ筋からずれていないか・エウリカさんならではの所を、一緒に確かめます）',
   'やったこと・困ったことを、下の「毎週の記録」に書く',
   '12/9（J さんの会）・12/11（エースケさんとの会）の参加登録（体調しだいで、顔を出すだけでも大丈夫です）',
  ],
  'decide': [
   '1本目の LP を見て、直すところ',
   '見本にする<b>お客さま2〜3人</b>（架空でも、無料・少額で作らせてくれる知り合いでも）',
   'ココナラに出す<b>最初の値段</b>（実績がつくまでの値段）',
   '交流会（守成クラブなど）に持っていく<b>自己紹介とチラシ</b>',
  ],
  'prompts': [('Web制作の作業場所を、Claude Code に作る', '103_Web制作を受ける作業場所をClaudeCodeに作る.md',
     ['Mac に Claude Code を入れる（Claude の有料プランが必要です。入れ方は 1回目（12/5）に一緒に）',
      'デスクトップなどに作業用のフォルダを1つ作る（例：<code>web-seisaku</code>）',
      'そのフォルダで Claude Code を開き、「指示文をコピー」を押して貼る',
      'Claude が作ったものの一覧を見せて止まります。読んで「OK」と返すと次へ進みます'])],
  'release_on': '2026-12-05',  # 1回目の当日の朝8時に公開＋ご案内（社長「当日でいい」）。11/13 は実施せず、2026-11-30 社長「明日の朝に出して」で 12/1 に
  'record_fields': WEB_FIELDS,
  'weeks': ('2026-11-30', 14),  # 11/30 の週から2月末まで（2026-11-30 1回目が 12/1 になり引き直し）
  'log': [('11/10', '初回の相談', '目標（3か月後に月30万円・1年後に月100万円）と進め方を共有。今日のメモと戦略表のたたき台をお渡し'),
          ('12/5', '1回目', '戦略表をすり合わせ。バナーより先に LP から、実績がつくまでは安めに出して声を集める。Claude Code に再挑戦して、自分の屋号の LP を1本作ることに。交流会は守成クラブ（藤沢）に入る予定。次回は 12/23（水）10:00〜')],
 },
 {
  # Chizuさん：事業戦略ではなく、会社の仕事の自動化に取り組む（2026-11-10 社長「事業戦略ないからどうしよう」→「取り組むこと」で組む）
  'slug': 'q7hmegye8y', 'appId': '20261010-4eaa8800',
  'name': '鈴木 千寿子',
  'title': 'Chizuさんの、注文書まわりの自動化',
  'updated': '2026-11-17',
  'course': '3か月モニター（全6回）　3 / 6 回済み',
  'next': '4回目（日程はご都合のよいときに予約ページから）：BL番号と最新の ETA を更新できる Excel に挑戦／保管を Power Automate でできるか',
  'goals': [('いま', '注文書の保管・名前付けは手作業', False), ('ゴール', '受け取ったら自動で名前を付けて保管', True), ('その先', '船便のトラッキングも自動に', False)],
  'goal_note': 'Copilot エージェントで、注文請書の名前を作れるようになりました（11/17）。保管はエージェントでは制限があるので、Power Automate で試します。次は船便の BL番号と ETA です。',
  'focus_title': '取り組むこと',
  'focus': [
   '<b>注文受け書（PDF）の名前付けと保管を、Copilot エージェントで</b>：PDF を添付して「名前を作って」と言うと、<code>日付_取引先名_注文番号.pdf</code> の名前と、<b>会社の共有フォルダのどこに保管するか</b>（例：注文請書／2026／07）、記録の1行が返ってくる形。11/7 にいただいた3枚では、この決まりで3枚とも正しい名前になりました',
   '<b>段階1</b>：エージェントが名前と保管先を出し、Chizuさんがその名前に変えて共有フォルダへ移す（1枚30秒ほど）。<b>段階2</b>：共有フォルダが SharePoint・Teams なら、Copilot Studio で、受付のフォルダに入れるだけで名前付けから共有フォルダへの保管まで自動に。社内サーバーの共有フォルダなら、保管の所は Power Automate デスクトップで。まず段階1から始めます',
   '<b>次：船便の BL番号と最新の ETA を更新できる Excel</b>（新規エージェントで）',
  ],
  'weekly': '①今週やったこと　②できたこと・減った手間　③つまずいたこと・来週やること1つ',
  'homework': ['BL番号と最新の ETA を更新できる Excel に、新規エージェントを使って挑戦してみる（つまずいたら、まず Copilot に「私はシステムに強くない初心者なので、次に何をすればいいか1つずつ教えてください」と相談）', 'うまくいった聞き方・直した所は、エージェントの指示文かナレッジに足していく', '4回目の日程を、予約ページから入れる'],
  'decide': [
   'ファイル名に入れる<b>注文番号</b>はどちらを使うか',
   'ファイル名の<b>日付</b>の形',
   '<b>取引先名</b>の書き方（略し方をそろえる）',
   '<b>Copilot Studio</b> も使えるか（段階2：フォルダに入れるだけで保管まで自動にする所）',
   '保管する<b>共有フォルダ</b>の場所（SharePoint・Teams か、社内サーバーか）と、フォルダの分け方（年／月か、得意先ごとか）',
   '得意先の一覧を会社のシステムから出せるか（取引先の対応表の元になります）',
  ],
  'prompts': [('注文請書の名前付けエージェント（Copilot）', '~/remenow-docs/hatarakikata-consul/chizu/01_エージェントの指示文.md',
     ['Microsoft 365 Copilot を開き、「エージェント」→「エージェントを作成」→「構成」のタブを開く（17日に画面を見ながら一緒にやります）',
      '名前は「注文請書の名前付け」、説明は「注文請書の PDF から、保管用のファイル名と記録の1行を作る」',
      '「指示」の欄に、下の「指示文をコピー」で写したものを貼る。【決めること】の4か所と共有フォルダの名前は、17日に一緒に決めて書き換えます',
      'テスト欄で注文請書の PDF を1枚添付し、「この注文請書の名前を作って」と送る',
      '判定が <b>OK</b> のものだけ、新しいファイル名をコピーして名前を変え、表の「保管先」の共有フォルダへ移す。<b>要確認</b> のものは名前を変えずに、PDF を目で見て決める',
      '取引先の対応表と記録用の Excel のひな形は、必要になったらお渡しします（社名がずれる取引先が出てきたときなど）']),
   ('【毎日の仕事に】まず1回だけ：Copilot の設定に入れる短い決まり', 'copilot/C16_カスタム指示に入れる短い版.md',
     ['Copilot Chat の「設定」→「パーソナライズ」→「カスタム指示」をオンにする（画面の名前は会社の設定で少し違います）',
      '下の「指示文をコピー」で写して貼り、保存する',
      '「新しいチャット」で「あなたが守る決まりを3つ教えて」と聞き、決まりが返ってくれば効いています。これで、推測で埋めない・勝手に送らないが毎回効きます',
      'この欄が無い・変えられないときは、使うたびに会話の最初にこれを貼ります']),
   ('【毎日の仕事に】お客さまのメールへの返信案', 'copilot/C05_メール返信案.md',
     ['Copilot Chat に、下の指示文と、届いたメールの本文を貼る（英語のメールでも大丈夫です）',
      '納期・数量・金額・お受けできるかは【空欄】のまま返ってきます。Chizuさんが決めて入れます',
      'できた文を Outlook に写して、送信は自分で押します']),
   ('【毎日の仕事に】いつもの返事を定型文集にする', 'copilot/C04_定型文集.md',
     ['よく書く返事（納期のご案内・注文の受付・書類の送付・遅れのお詫び など）を、過去に送ったメールから3〜5通選ぶ',
      '下の指示文と一緒に貼ると、場面ごとの定型文集になります。変わる所だけ【 】の空欄です',
      'できた定型文集は、返信案（上）を作るときに一緒に貼ると、Chizuさんの会社の言い回しになります']),
   ('【毎日の仕事に】自分の仕事の手順書（休む日・引き継ぎ・監査に）', 'copilot/C03_手順書.md',
     ['手順書にしたい仕事を1つ選ぶ（例：注文請書の受付から保管まで）',
      '下の指示文を貼り、ふだんのやり方を話し言葉で書いて送る。足りない所は Copilot が1つずつ聞いてきます',
      'できた手順書は、初めての人が読んでできるかを、ほかの方に見てもらうと確実です']),
   ('【毎日の仕事に】Excel の表を、壊さずに集計・確認してもらう', 'copilot/C13_Excelの表を壊さない.md',
     ['集計したい Excel を開き、Excel の Copilot か Copilot Chat に下の指示文を貼る',
      '数式や書式を変えずに、答えの数字と「どの列をどう計算したか」が返ってきます',
      '返ってきた手順で、1〜2か所だけ自分で確かめてから使います']),
   ('【毎日の仕事に】外に出す前に、Copilot の答えを確かめる', 'copilot/C15_答えを確かめる.md',
     ['できればもう1つ「新しいチャット」を開き、下の指示文と、確かめたい文（メールの案など）を貼る',
      'おかしい所・推測で埋めた所が表で返ってきます。直すのは自分です'])],
  'release_on': '2026-11-11',  # 2026-11-11 社長「今日出して」（Copilot エージェントが使えると分かった）。当日20時に Worker が公開＋ご案内
  'release_intro': 'Copilot エージェントが会社で使えると伺い、うれしいです。15日の面談の前に、先に「あなた専用のページ」をお送りします。\n注文請書の名前付けエージェントの指示文と作り方、毎日の仕事に使える Copilot の指示文6本が入っています。15日までに試していただいても、当日一緒に作るのでも大丈夫です。',
  'record_fields': WORK_FIELDS,
  'weeks': ('2026-11-09', 13),
  'log': [
   ('10/10', '初回面談', '困っていることと進め方を共有'),
   ('10/23', '1回目', '注文書の保管を Power Automate で。ファイル名の自動付けは未完'),
   ('11/2', '2回目', 'Power Automate は難しく、Copilot エージェントが会社で使えるかもしれないと分かった。使えない場合に備えて Power Automate 前提の形も用意する'),
   ('11/7', '—', '注文受け書の PDF を受け取り、確認（取引先名だけ条件つきで、ほぼ全部自動の見込み）'),
   ('11/10', '—', 'Copilot エージェントの指示文と作り方を用意（このページの「お渡しした指示文」）'),
   ('11/11', '—', '会社で Copilot エージェントが使えると分かった。Copilot エージェントで組むことに'),
   ('11/17', '3回目', 'Copilot エージェントで注文請書の名前を作れた。保管は制限があり、Power Automate で次回チャレンジ。次は BL番号と ETA の Excel'),
  ],
 },
]

CSS = '''
:root{--bg:#FBF6EC;--card:#fff;--ink:#1F2A44;--sub:#4A5470;--line:#EADFC8;--accent:#FF7A59;--hl:#FFB199;--soft:#F6EBD3;--ok:#2E9D74;color-scheme:light}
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
.kg{overflow-x:auto;margin-top:10px;border:1px solid var(--line);border-radius:12px}
.kg table{min-width:0;width:max-content;font-size:13.5px}
.kg th,.kg td{border-bottom:1px solid var(--line);border-right:1px solid var(--line);padding:6px;vertical-align:top}
.kg thead th{background:var(--soft);font-size:12.5px;color:var(--sub);white-space:normal;width:150px;min-width:150px}
.kg thead th:first-child{width:auto;min-width:0}
.kg tbody th{position:sticky;left:0;z-index:1;background:var(--card);font-size:13px;white-space:nowrap;padding:8px 10px}
.kg tbody th small{display:block;color:var(--accent);font-weight:900}
.kg thead th:first-child{position:sticky;left:0;z-index:2}
.kg textarea{font:inherit;font-size:15px;width:100%;min-height:58px;box-sizing:border-box;border:1px solid transparent;border-radius:8px;background:transparent;color:var(--ink);padding:6px;resize:vertical}
.kg textarea:hover,.kg textarea:focus{border-color:var(--line);background:var(--bg)}
.kg tr.now th,.kg tr.now td{background:#FFF8E1}
.kg tr.future th,.kg tr.future td{opacity:.45}
.kg tr.done th{color:var(--ok)}
.kg td.b{white-space:nowrap}.kg td.b button{font-size:13px;padding:6px 12px}
footer{margin-top:20px;font-size:12.5px;color:var(--sub)}
@media (max-width:600px){.goals{grid-template-columns:repeat(2,minmax(0,1fr))}.kg thead th{width:130px;min-width:130px}}
'''

JS = r'''
// 毎週の記録：縦が週・横が項目の表（2026-11-10 社長「週が縦軸、ほかの項目が横軸」）。保存は1週1行、同じ週は最後の記録を出す
const API=location.pathname.replace(/\/$/,'')+'/log';
const pad=n=>String(n).padStart(2,'0');
const today=new Date(),t0=new Date(today.getFullYear(),today.getMonth(),today.getDate());t0.setDate(t0.getDate()-((t0.getDay()+6)%7));
const curMon=t0.getFullYear()+'-'+pad(t0.getMonth()+1)+'-'+pad(t0.getDate());
const rows=[...document.querySelectorAll('#kg tbody tr')];
rows.forEach(tr=>{const m=tr.dataset.mon;if(m===curMon){tr.classList.add('now');tr.querySelector('th').insertAdjacentHTML('beforeend','<small>今週</small>')}else if(m>curMon){tr.classList.add('future');tr.querySelectorAll('textarea,button').forEach(x=>x.disabled=true)}});
const rowItems=tr=>[['週',tr.dataset.wk],...[...tr.querySelectorAll('textarea')].map(el=>[el.dataset.f,el.value.trim()]).filter(x=>x[1])];
function fill(logs){const last={};(logs||[]).forEach(o=>{const w=(o.items||[]).find(x=>x[0]==='週');if(w)last[w[1]]=o});
 let n=0;rows.forEach(tr=>{const o=last[tr.dataset.wk];if(!o)return;n++;const m=Object.fromEntries(o.items);tr.classList.add('done');tr.querySelectorAll('textarea').forEach(el=>{el.value=m[el.dataset.f]||''})});
 document.getElementById('cnt').textContent=n?('記録した週 '+n+'週'):'まだ記録はありません'}
fetch(API).then(r=>r.json()).then(d=>fill(d.logs)).catch(()=>{document.getElementById('cnt').textContent='記録を読み込めませんでした。時間をおいて開き直してください'});
document.getElementById('kg').addEventListener('click',async e=>{const b=e.target.closest('button[data-save]');if(!b)return;const tr=b.closest('tr');const it=rowItems(tr);if(it.length<2){b.textContent='何か書いてから';setTimeout(()=>b.textContent='記録する',1600);return}
 b.disabled=true;b.textContent='送っています…';
 try{const r=await fetch(API,{method:'POST',headers:{'content-type':'application/json'},body:JSON.stringify({items:it})});const d=await r.json();if(!r.ok)throw new Error(d.error||r.status);fill(d.logs);b.textContent='記録しました'}
 catch(err){b.textContent='送れませんでした'}finally{b.disabled=false;setTimeout(()=>b.textContent='記録する',2500)}});
function copy(t,b,lab){const ok=()=>{b.textContent='コピーしました';b.classList.add('done');setTimeout(()=>{b.textContent=lab;b.classList.remove('done')},1600)};try{navigator.clipboard.writeText(t).then(ok,()=>prompt('コピーしてください',t))}catch(_){prompt('コピーしてください',t)}}
document.querySelectorAll('[data-cp]').forEach(b=>b.onclick=()=>copy(document.getElementById(b.dataset.cp).textContent,b,'指示文をコピー'));
'''

def ck(items):
    return '<ul class="ck">' + ''.join(f'<li>{x}</li>' for x in items) + '</ul>'

def build(c):
    nav, body = [('next', '次回'), ('goal', 'ゴール')], []
    body.append(f'<h2 id="next">次回の面談</h2>\n<div class="card next"><b>{E(c["next"])}</b></div>')
    goals = ''.join(f'<div class="{"hot" if h else ""}"><small>{E(a)}</small><b>{E(b)}</b></div>' for a, b, h in c['goals'])
    cols = min(4, len(c['goals']))
    body.append(f'<h2 id="goal">ゴール</h2>\n<div class="goals" style="grid-template-columns:repeat({cols},minmax(0,1fr))">{goals}</div>\n<p class="small">{E(c["goal_note"])}</p>')
    if c.get('heard') or c.get('talked'):
        nav.append(('memo', '最初の面談'))
        body.append(f'<h2 id="memo">{E(c["first_title"])}</h2>' + (f'<div class="card"><h3>うかがったこと</h3>{ck(c["heard"])}</div>' if c.get('heard') else '') + (f'<div class="card"><h3>お話ししたこと</h3>{ck(c["talked"])}</div>' if c.get('talked') else ''))
    if c.get('combos'):
        nav.append(('senryaku', '事業戦略'))
        combos = ''.join(f'<tr><td class="m">{E(a)}</td><td>{E(b)}</td><td><b>{E(m)}</b></td><td>{E(w)}</td></tr>' for a, b, m, w in c['combos'])
        body.append(f'<h2 id="senryaku">{E(c["strategy_title"])}</h2>\n<div class="card"><div class="tbl"><table><tr><th>組み合わせ</th><th>中身</th><th>月の売上</th><th>向いている時期</th></tr>{combos}</table></div>\n<p class="small" style="margin-top:8px">{E(c.get("combo_note", ""))}</p></div>' + (f'<div class="card"><h3>考え方</h3>{ck(c["think"])}</div>' if c.get('think') else ''))
    if c.get('focus'):
        nav.append(('focus', c['focus_title']))
        body.append(f'<h2 id="focus">{E(c["focus_title"])}</h2>\n<div class="card">{ck(c["focus"])}</div>')
    if c.get('plan'):
        nav.append(('plan', '週ごとの計画'))
        plan = ''
        for a, d, do, made, chk in c['plan']:
            if do is None:
                plan += f'<tr class="rv"><td class="m">{E(a)}<small>{E(d)}</small></td><td colspan="3"><b>{E(c["review_day"])}</b></td></tr>'
            else:
                plan += f'<tr><td class="m">{E(a)}<small>{E(d)}</small></td><td>{do}</td><td>{made}</td><td>{chk}</td></tr>'
        body.append(f'<h2 id="plan">週ごとの計画</h2>\n<div class="card"><div class="tbl"><table><tr><th>いつ</th><th>やること</th><th>できあがるもの</th><th>確かめること</th></tr>{plan}</table></div></div>')
    body.append(f'<div class="card"><h3>毎週の振り返り（15分・毎週同じ曜日）</h3><p>{E(c["weekly"])}。書く場所は下の「<a href="#kiroku">毎週の記録</a>」です。</p></div>')
    if c.get('judge'):
        nav.append(('judge', '見直し'))
        judge = ''.join(f'<tr><td class="m">{E(a)}</td><td>{b}</td></tr>' for a, b in c['judge'])
        body.append(f'<h2 id="judge">見直しの日の決め方</h2>\n<div class="card"><div class="tbl"><table style="min-width:0"><tr><th style="width:36%">そのときの状態</th><th>次にやること</th></tr>{judge}</table></div></div>')
    nav.append(('homework', '宿題'))
    body.append(f'<h2 id="homework">次回までの宿題</h2>\n<div class="card">{ck(c["homework"])}</div>' + (f'<div class="card"><h3>次回、一緒に決めること</h3>{ck(c["decide"])}</div>' if c.get('decide') else ''))
    if c.get('prompts'):
        nav.append(('prompt', '指示文'))
        ps = ''
        for i, (t, f, steps) in enumerate(c['prompts']):
            ps += f'''<div class="card"><h3>{E(t)}</h3><ol>{''.join(f"<li>{s}</li>" for s in steps)}</ol>
<div class="bar" style="margin-top:12px"><span class="small">指示文（全部コピーして貼る）</span><button type="button" data-cp="p{i}">指示文をコピー</button></div>
<pre id="p{i}">{E(prompt_body(f))}</pre></div>'''
        body.append(f'<h2 id="prompt">お渡しした指示文</h2>\n{ps}')
    nav += [('kiroku', '毎週の記録'), ('mendan', '面談の記録')]
    from datetime import date, timedelta
    WD = '月火水木金土日'
    start, n = c['weeks']; mon0 = date.fromisoformat(start)
    head = '<th>週</th>' + ''.join(f'<th>{E(l)}</th>' for l, ph, w in c['record_fields']) + '<th></th>'
    rows = ''
    for i in range(n):
        m = mon0 + timedelta(weeks=i); su = m + timedelta(days=6)
        wk = f'{m.month}/{m.day}（月）〜{su.month}/{su.day}（日）'
        cells = ''.join(f'<td><textarea data-f="{E(l)}" aria-label="{E(wk)} {E(l)}"' + (f' placeholder="{E(ph)}"' if ph and i == 0 else '') + '></textarea></td>' for l, ph, w in c['record_fields'])
        rows += f'<tr data-mon="{m.isoformat()}" data-wk="{E(wk)}"><th>{m.month}/{m.day}〜{su.month}/{su.day}</th>{cells}<td class="b"><button type="button" data-save>記録する</button></td></tr>'
    body.append(f'''<h2 id="kiroku">毎週の記録（実績メモ）</h2>
<div class="card"><p class="small">縦が週、横が項目です。<b>今週の行</b>（色のついた行）に書いて、右はしの「記録する」を押してください。しのみほに届き、ここに残ります。書き忘れた週は、あとから書いても大丈夫です。<b>7日書かれていないと、お知らせのメールが届きます。</b>書けない週は「今週は進めなかった」の一言だけでも大丈夫です。</p>
<div class="kg"><table id="kg"><thead><tr>{head}</tr></thead><tbody>{rows}</tbody></table></div>
<p class="small" id="cnt" style="margin-top:10px"></p></div>''')
    logs = ''.join(f'<tr><td class="m">{E(d)}</td><td>{E(n)}</td><td>{E(t)}</td></tr>' for d, n, t in c['log']) or '<tr><td colspan="3" class="sub">面談のたびに、決まったことをここに足していきます。</td></tr>'
    body.append(f'<h2 id="mendan">面談の記録</h2>\n<div class="card"><div class="tbl"><table style="min-width:0"><tr><th>日付</th><th>回</th><th>決まったこと</th></tr>{logs}</table></div></div>')
    return f'''<!doctype html><html lang="ja"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="robots" content="noindex,nofollow">
<title>{E(c["title"])}</title>
<link href="https://fonts.googleapis.com/css2?family=Zen+Maru+Gothic:wght@500;700;900&display=swap" rel="stylesheet">
<style>{CSS}</style></head><body>
<div class="wrap">
<header><p class="to">{E(c["name"])} さま 専用ページ</p>
<h1><span class="mk">{E(c["title"])}</span></h1>
<p class="meta">{E(c["course"])}　／　最終更新 {E(c["updated"])}（面談のたびに、このページを直していきます。URL はこのままです）</p></header>
<nav aria-label="このページの目次">{''.join(f'<a href="#{k}">{E(v)}</a>' for k, v in nav)}</nav>
{chr(10).join(body)}
<footer>このページは {E(c["name"])} さま専用です。ほかの方には渡さないでください。／しのみほ（四戸美穂）・株式会社リミー</footer>
</div>
<script>{JS}</script>
</body></html>'''

def kv(*args, input=None):
    r = subprocess.run(['npx', 'wrangler', 'kv', 'key', *args, '--namespace-id', NS, '--remote'], cwd=WORKER, capture_output=True, text=True, input=input)
    if r.returncode != 0:
        raise SystemExit('wrangler: ' + (r.stderr or r.stdout)[-500:])
    return r.stdout

def kv_json(key):
    r = subprocess.run(['npx', 'wrangler', 'kv', 'key', 'get', key, '--namespace-id', NS, '--remote'], cwd=WORKER, capture_output=True, text=True)
    if r.returncode != 0:
        if '404' in (r.stderr + r.stdout): return None
        raise SystemExit('wrangler: ' + (r.stderr or r.stdout)[-500:])
    out = r.stdout
    try: return json.loads(out)
    except ValueError: return None

def kv_put_file(key, path):
    kv('put', key, '--path', path)

def ensure_slug(c):
    """申込に okyakuSlug があればそれを使う。無ければ c['slug']（無ければ作る）で登録して、申込にもつなぐ。"""
    app = kv_json(f'app:{c["appId"]}')
    if not app: raise SystemExit(f'申込 {c["appId"]} が見つかりません')
    slug = app.get('okyakuSlug') or c.get('slug')
    if not slug:
        import secrets
        a = 'abcdefghijkmnpqrstuvwxyz23456789'
        slug = ''.join(secrets.choice(a) for _ in range(10))
        print(f'  新しい slug：{slug}（CUSTOMERS の slug に書いておく）')
    if app.get('okyakuSlug') != slug:
        app['okyakuSlug'] = slug
        tmp = os.path.join(OUT, f'_app_{slug}.json'); json.dump(app, open(tmp, 'w'), ensure_ascii=False); kv_put_file(f'app:{c["appId"]}', tmp); os.remove(tmp)
    return slug, app

if __name__ == '__main__':
    from datetime import datetime, timezone, timedelta
    dry = '--dry' in sys.argv
    only = [a for a in sys.argv[1:] if not a.startswith('--')]
    os.makedirs(OUT, exist_ok=True)
    for c in CUSTOMERS:
        if only and c.get('slug') not in only: continue
        page = build(c)
        if dry:
            p = os.path.join(OUT, f'{c.get("slug") or c["appId"]}.html'); open(p, 'w', encoding='utf-8').write(page); print('wrote', p); continue
        slug, app = ensure_slug(c)
        p = os.path.join(OUT, f'{slug}.html'); open(p, 'w', encoding='utf-8').write(page)
        kv_put_file(f'okyaku:{slug}:html', p)
        m = kv_json(f'okyaku:{slug}') or {'slug': slug, 'appId': c['appId'], 'name': app.get('name', c['name']), 'createdAt': datetime.now(timezone.utc).isoformat()}
        today = datetime.now(timezone(timedelta(hours=9))).date().isoformat()
        if c.get('release_on'):
            m['releaseOn'] = c['release_on']
            if c.get('release_intro'): m['releaseIntro'] = c['release_intro']
            else: m.pop('releaseIntro', None)
            if c['release_on'] > today and m.get('active'):  # 当日まで出さない（2026-11-10 社長）
                m['active'] = False; m.pop('activatedAt', None); m.pop('lastAlertAt', None)
        if '--release' in sys.argv and not m.get('active'):
            m['active'] = True; m['activatedAt'] = datetime.now(timezone.utc).isoformat()
        m['updatedAt'] = datetime.now(timezone.utc).isoformat()
        mp = os.path.join(OUT, f'_meta_{slug}.json'); json.dump(m, open(mp, 'w'), ensure_ascii=False); kv_put_file(f'okyaku:{slug}', mp); os.remove(mp)
        print(f'{c["name"]}：https://shinomiho-line.remeops.workers.dev/p/{slug}　' + ('公開中（見張りあり）' if m.get('active') else (f'{m["releaseOn"]} の朝8時（当日に入れたら夜20時）に公開＋ご案内メール' if m.get('releaseOn') else 'まだ出していない（社長の「出して」待ち）')))
