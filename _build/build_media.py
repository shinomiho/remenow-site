# -*- coding: utf-8 -*-
"""リミーのメディア /media/ を作る（2026-11-24）。名前は NAME を直す（メニューとフッターは build_pages.py）。
取材記事は INTERVIEWS に1件足す（公開の許可をもらったものだけ。作り話は載せない）。
実行: python3 _build/build_media.py（リポジトリ直下で）
2026-12-01 人的資本経営寄りに（社長決定）：中小企業の実践例と、社労士・専門家に取材する。
コラム記事の下の案内先は月1回の説明会（reme/#seminar）。取材記事には営業の案内を出さない（取材と営業は混ぜない）。
"""
import json, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from build_pages import head, NAV, FOOTER, ROOT, ORG, PERSON

NAME = 'WHY WE STAY'
SUB = 'いる理由'
TAG = '中小企業の人的資本経営を、人が続く現場に聞く。'
SEMINAR_URL = 'reme/#contact'  # 30分の無料相談（2026-12-01 説明会をやめた）
# dict(slug, company, industry, person, title, desc, img, date, body)
INTERVIEWS = []
# 公開前の最終確認（2026-12-03 社長「公開する前の状態で最終確認をしたい」）。取材先に見せる「公開したときの姿」。
# INTERVIEWS と同じ dict に genko=<原稿確認ページの id> を足して入れると media/genko/<id>/kakunin/ に書き出す。
# 検索に出さない（noindex）。記事一覧・sitemap・RSS・サイト内検索には入らない。OK が出たら同じ dict を INTERVIEWS に移す（genko を消す）。
# 手順は remenow-docs eigyo/shuzai/00_文章取材の流れ.md
PREVIEWS = [{'slug': 'hirata-whywestay', 'company': '株式会社LulianAgency', 'industry': '外国人材の紹介・定着支援', 'person': '平田 峻一朗', 'title': '初めての外国人採用。長く働ける職場は、お互いを知ることから。', 'desc': '外国人の社員を迎えたものの、言葉や文化の違いがあって、会社がその人とうまく向き合えない。福岡を拠点に外国人材の紹介をしている株式会社LulianAgency の平田峻一朗さんのもとには、そんな会社からの相談が多く届きます。', 'img': 'genko/hirata-vj6gmlg9xt/img/thumb.jpg', 'date': '2026.12.04', 'body': '<p><img class=\"fig\" src=\"../img/thumb.jpg\" width=\"1200\" height=\"675\" alt=\"平田峻一朗さん\"></p><div class="m-ans"><b>この記事のまとめ</b><ul><li>外国人を初めて雇う会社が多いので、紹介の前に「受け入れの進め方」から一緒に考える</li><li>採用後も会社へのヒアリングと本人との面談を続ける。本人には仕事だけでなく生活や困っていることも聞く</li><li>言葉や習慣の違いを感じたときこそ、お互いが大切にしていることを伝え合う。一人ひとりの強みを活かせる役割を一緒に考える。</li></ul></div><p>外国人の社員を迎えたものの、言葉や文化の違いがあって、会社がその人とうまく向き合えない。福岡を拠点に外国人材の紹介をしている株式会社LulianAgency の平田峻一朗さんのもとには、そんな会社からの相談が多く届きます。</p><p>外国人を雇うのが初めての会社からもご相談が多くあるそうです。だから平田さんは、人を紹介して終わりにしません。紹介の前に受け入れの進め方を一緒に考え、採用のあとも、会社と本人の両方の話を聞き続けます。</p><p>人が続く会社で、何が変わったのか。5つの質問に、文章で答えていただきました。</p><h2>1. 伴走した会社で、人が続くようになった場面を一つ教えてください。何が変わりましたか。</h2><p>外国人を初めて雇った会社で、最初は言葉や文化の違いもあって、会社が本人と向き合えていませんでした。</p><p>変わったのは、仕組みより関わり方です。ミスをしたときに「なぜ間違えたの」ではなく「どうしようと思ったの」と聞く。そういう小さな関わりで、本人が「この会社で良かった」と思える瞬間が増えていきました。</p><h2>2. 会社に入って最初にすることは何ですか。</h2><p>まず、会社の話をじっくり聞きます。どんな人に来てほしいのか、受け入れの準備はどこまでできているのか。</p><p>外国人の雇用が初めての会社が多いので、紹介の前に、受け入れの進め方を一緒に考えるところから始めます。</p><h2>3. 会社と働く人の間に立つとき、いちばん気をつけていることは何ですか。</h2><p>会社へのヒアリングと、紹介した方との面談をしています。本人には、仕事のことだけでなく、そのほか困っている事なども聞きます。</p><p>また会社の方には、言葉や習慣の違いを感じたときこそ、ご本人の思いに耳を傾け、職場で大切にしていることも言葉にして伝えてほしいとお話ししています。そうした日々の対話を通じて、お互いを理解しようとすること、相手の立場に寄り添う心を持つことが、異文化理解の第一歩だと思っています。</p><h2>4. 支援が終わったあとも、その会社に残っていてほしいものは何ですか。</h2><p>「関わり方」です。定着の本質は、仕組みより関わり方だと思っています。</p><p>入ったあとのキャリアの道筋を、会社と本人が一緒に描ける状態が残っていてほしいです。</p><h2>5. 一緒に組みたいのは、どんな方ですか。</h2><p>紹介した方のサポートや、会社の組織づくりを一緒に支えてくださる方です。働くご本人と受け入れる職場の両方に耳を傾け、お互いの文化や考え方を知ることを大切にしてくださる方とつながれたらうれしいです。</p><p>採用だけでなく、入社後の定着やキャリアまで見据えた支援は、これからますます大事になると思っています。</p><h2>話を聞いた人</h2><p><b>平田 峻一朗（ひらた しゅんいちろう）</b><br>株式会社LulianAgency\u3000代表 平田 峻一朗さん</p><p>株式会社LulianAgency 代表。福岡を拠点に、日本人・外国人の人材紹介と企業の採用支援を行っています。採用後の定着支援にも伴走。またオンラインの1on1交流会を主催しており、累計の参加者数は1000名以上、開催実績は1年半で70回以上。社名の「ルリアン」は、フランス語で「縁・つながり」を意味する Le Lien から。</p><h2>編集後記</h2><p>平田さんの話で印象に残ったのは、「紹介の前」と「採用の後」に、ほとんどの時間を使っていることでした。人材紹介というと、人と会社を引き合わせるところが仕事の中心に見えます。でも平田さんは、受け入れの準備と、入ったあとの面談に時間を割いている。</p><p>名前を正しく呼ぶ、ミスの理由ではなく次にどうしたいかを聞く。外国人の社員に限らず、どの職場でも、人が続くかどうかはこういう小さな関わりの積み重ねで決まるのだと思います。</p><p>11月30日（月）、平田さんが主催するオンラインの1on1交流会に参加しました。会の組み立ても、そこで出会った方々も素敵で、平田さんが「縁・つながり」を社名にした理由が分かった気がしました。</p><p class="src"><a href="https://lulianagency.com/" target="_blank" rel="noopener">株式会社LulianAgency</a><br><a href="https://note.com/hiraichiro" target="_blank" rel="noopener">平田さんの note</a></p>', 'genko': 'hirata-vj6gmlg9xt'}]
KAKUNIN = ('<div style="background:#fff4cc;border:1px solid #d9a81e;border-radius:6px;padding:14px 18px;margin:0 0 28px;font-size:15px;line-height:1.8">'
           '<b>公開前の最終確認用のページです（まだ公開していません）。</b><br>公開すると、このままの形で載ります。このままでよければ、メールで「OK」とお返事ください。'
           '直したいところがあれば、メールでお知らせいただくか、<a href="media/genko/{g}/">前の原稿確認のページ</a>でもう一度直して送ってください。</div>')
# 先頭が表紙の大きい枠。seo＝検索に出る題（空なら title）。faq は本文に出し、同じ文から JSON-LD も作る
# テーマ（2026-12-02 社長「人的資本経営・定着と離職・採用で見出しを分けて管理」）。記事の themes に key を1〜2個。先頭が主のテーマ。
# cat（データ・現場で使う・制度を読む・編集部から）は記事の種類、themes は中身の分野。一覧の切り替えと検索に使う
THEMES = [('jinteki', '人的資本経営'), ('teichaku', '定着・離職'), ('saiyo', '採用'), ('taiwa', '職場と対話')]
TN = dict(THEMES)
COLUMNS = [
 dict(slug='ikukyu-2025', themes=['taiwa', 'jinteki'], cat='データ', date='2026.12.04', title='男性の育休取得率は50.9%。職場の規模で、どれだけ違うか',
      seo='男性の育休取得率【令和7年度・最新】50.9%、事業所の規模別・取得期間の一覧｜厚生労働省 雇用均等基本調査',
      desc='令和7年度の育児休業取得率は、男性50.9%、女性88.3%。男性は前年の40.5%から10.4ポイント上がりました。事業所の規模別では、500人以上の60.7%に対し、5～29人は42.9%。取得期間の違いとあわせて、厚生労働省の雇用均等基本調査からまとめました。',
      faq=[('男性の育休取得率は何%ですか。','厚生労働省の令和7年度雇用均等基本調査では50.9%です。前年度の40.5%から10.4ポイント上がりました。女性は88.3%です。令和5年10月1日から令和6年9月30日までに配偶者が出産した男性のうち、令和7年10月1日までに育児休業を始めた人（申し出た人を含む）の割合です。'),
           ('小さな職場ほど、男性の育休取得率は低いのですか。','事業所の規模別では、500人以上が60.7%、100～499人が54.6%、30～99人が49.9%、5～29人が42.9%で、規模が小さいほど低くなっています。ただし、規模そのものが理由だと示した数字ではありません。'),
           ('男性の育休は、どのくらいの期間取られていますか。','令和6年度に育休を終えて職場に戻った男性では、「1か月～3か月未満」が30.3%で最も多く、「2週間～1か月未満」が28.0%で続きます。2週間未満は合わせて20.9%です。女性は「12か月～18か月未満」31.4%、「10か月～12か月未満」28.7%が多くなっています。')]),
 dict(slug='kashika-shishin-2026', themes=['jinteki'], cat='制度を読む', date='2026.12.02', title='人的資本可視化指針が2026年3月に改訂。中小企業は、どこを読めばいいか',
      seo='人的資本可視化指針の改訂（2026年3月）を中小企業向けに要約｜変わった点と、読むべき3つの箇所',
      desc='2026年3月23日、内閣官房・金融庁・経済産業省が「人的資本可視化指針」の改訂版を公表しました。2022年の初版から何が変わったのか、上場していない中小企業はどこを読めばいいのかを、原本に沿ってまとめました。',
      faq=[('人的資本可視化指針は、いつ改訂されましたか。','2026年（令和8年）3月23日に、内閣官房・金融庁・経済産業省が改訂版を公表しました。初版は2022年8月です。'),
           ('中小企業も、この指針に従う義務がありますか。','指針は法令ではなく、考え方を示した手引きです。有価証券報告書での人的資本の記載が義務になっているのは上場会社などで、上場していない中小企業に直接の義務はありません。ただし改訂版は「企業規模に関わらず」様々な企業に向けたものだと書いています。'),
           ('改訂で、いちばん変わったのはどこですか。','初版では重要性の指摘にとどまっていた「経営戦略と人材戦略の連動」について、検討の手順（3つのステップ）と、「人的資本への依存・影響」「人的資本関連のリスク・機会」という2つの見方が加わりました。')]),
 dict(slug='nyusha-90nichi', themes=['teichaku', 'taiwa'], cat='現場で使う', date='2026.11.24', title='入社後3か月の面談で、何を聞くか。1か月目・2か月目・3か月目の質問リスト',
      seo='入社後3か月の面談で何を聞くか｜1か月目・2か月目・3か月目の質問例15',
      desc='新しく入った人との面談（1on1）で使える質問を、1か月目・2か月目・3か月目に分けて5つずつまとめました。面談のあとにすることと、避けたい聞き方も書いています。',
      faq=[('入社後の面談は、いつやるとよいですか。','決まった正解はありません。この記事では、慣れる1か月目、手ごたえが出る2か月目、先を考える3か月目の3回を区切りにしています。'),
           ('面談には、どのくらいの時間が必要ですか。','30分を目安にしています。全部の質問をする必要はなく、その日の様子を見て2つか3つ選べば足ります。'),
           ('面談で聞いたことを、人事評価に使ってもよいですか。','おすすめしません。評価に使われると思うと、本音を話しにくくなります。何を誰に伝えるかは、話を聞く前に本人に伝えておきます。')]),
 dict(slug='hajimeru-riyu', themes=['teichaku'], cat='編集部から', date='2026.11.24', title='辞めた理由ではなく、続いている理由を聞きたい', seo='',
      desc='このメディアを始める理由を、編集長の四戸美穂が書きました。'),
 dict(slug='rishokuritsu-2025', themes=['teichaku'], cat='データ', date='2026.11.24', title='離職率が高い業種、低い業種。16業種を並べると何が見えるか',
      seo='離職率の業種別ランキング【2025年・最新】16業種の一覧と全体平均13.7%',
      desc='2025年（令和7年）の離職率は全体で13.7%。最も高い宿泊・飲食は23.7%、最も低い金融・保険は6.6%。厚生労働省の雇用動向調査から16業種を順に並べました。',
      faq=[('2025年の離職率の平均は何%ですか。','厚生労働省の令和7（2025）年雇用動向調査では、全体で13.7%です。前年の14.2%から0.5ポイント下がりました。'),
           ('離職率がいちばん高い業種はどこですか。','16業種の中では「宿泊業、飲食サービス業」の23.7%です。パートタイムを含む常用労働者の数字です。'),
           ('離職率がいちばん低い業種はどこですか。','16業種の中では「金融業、保険業」の6.6%です。')]),
 dict(slug='shinsotsu-3nen', themes=['saiyo', 'teichaku'], cat='データ', date='2026.11.24', title='新卒の3年以内離職率は大卒31.2%。会社の規模で、どれだけ違うか',
      seo='新卒の3年以内離職率【2026年10月公表・最新】大卒31.2%・高卒36.9%、会社の規模別の一覧',
      desc='2023年3月卒の3年以内離職率は大卒31.2%、高卒36.9%。事業所の規模別では、5人未満の大卒58.2%から1,000人以上の24.2%まで差があります。厚生労働省の2026年10月公表分をまとめました。',
      faq=[('新卒の3年以内離職率は何%ですか。','2023年（令和5年）3月卒では、大卒31.2%、高卒36.9%、短大等卒43.1%、中卒54.5%です。厚生労働省が2026年10月23日に公表しました。'),
           ('小さな会社ほど、新卒は辞めやすいのですか。','大卒の3年以内離職率は、5人未満の事業所で58.2%、1,000人以上で24.2%と、規模が小さいほど高くなっています。ただし、規模そのものが理由だと示した数字ではありません。'),
           ('新卒の離職率は上がっていますか。','2023年3月卒は、前の年の卒業者と比べて、大卒が2.6ポイント、高卒が1.0ポイント下がりました。')]),
 dict(slug='yameru-riyu', themes=['teichaku', 'saiyo'], cat='データ', date='2026.11.24', title='前の会社を辞めた理由。男性と女性では、上位が違います',
      seo='仕事を辞めた理由ランキング【2025年・男女別】厚生労働省の調査から',
      desc='転職した人が前の仕事を辞めた理由を男女別にまとめました。「その他」と定年などを除くと、男性は「給料等収入が少なかった」9.9%、女性は「労働時間、休日等の労働条件が悪かった」12.9%が最多です。',
      faq=[('仕事を辞めた理由で多いものは何ですか。','「その他の個人的理由」や定年・契約期間の満了などを除くと、男性は「給料等収入が少なかった」9.9%、女性は「労働時間、休日等の労働条件が悪かった」12.9%が最も多い理由です（2025年）。'),
           ('人間関係で辞める人はどのくらいいますか。','転職して入社した人のうち、「職場の人間関係が好ましくなかった」を前職を辞めた理由に挙げた割合は、男性8.9%、女性11.5%です（2025年）。')]),
 dict(slug='sodan', themes=['taiwa', 'teichaku'], cat='データ', date='2026.11.24', title='相談できる人がいる人は94.8%。では、実際に相談した人は？',
      seo='職場のストレスを「相談できる人がいる」94.8%、「実際に相談した」71.2%｜厚生労働省 2025年',
      desc='仕事のストレスを相談できる人がいる人は94.8%。そのうち実際に相談したことがある人は71.2%でした。相談した相手や年代による違いを、厚生労働省の調査からまとめました。',
      faq=[('仕事のストレスを相談できる人がいる割合は何%ですか。','厚生労働省の令和7（2025）年労働安全衛生調査では94.8%です。そのうち、実際に相談したことがある人は71.2%、相談したことはない人は9.5%でした（残りは不明）。'),
           ('仕事のストレスは、誰に相談する人が多いですか。','実際に相談したことがある人では、「家族・友人」68.3%、「上司」56.6%、「同僚」53.8%です（複数回答）。'),
           ('強いストレスを感じている人はどのくらいいますか。','仕事や職業生活で強い不安、悩み、ストレスと感じる事柄がある人は67.5%です（2025年）。')]),
 dict(slug='rishokuritsu-keisan', themes=['teichaku', 'jinteki'], cat='現場で使う', date='2026.11.24', title='離職率の計算方法。国の式と、自社で使うときの3つの注意',
      seo='離職率の計算方法｜計算式と例、定着率との違い、自社で出すときの3つの注意',
      desc='離職率の計算式は「1年間の離職者数÷年初の人数×100」（雇用動向調査の場合）。計算例と、定着率・3年以内離職率との違い、自社の数字を業種平均と比べるときの注意をまとめました。',
      faq=[('離職率の計算式を教えてください。','厚生労働省の雇用動向調査では「離職者数÷1月1日現在の常用労働者数×100」です。年初に50人いて、1年間に6人が離職したら12.0%になります。'),
           ('離職率と定着率は、足すと100%になりますか。','同じ人たちを、同じ期間で数えたときだけ100%になります。1年間の離職率には、その年に入社して辞めた人も含まれるため、100%から引いても定着率にはなりません。'),
           ('離職率が何%だと高いのですか。','一律の線はありません。2025年の全体は13.7%ですが、業種によって6.6%から23.7%まで差があります。')]),
]
QUESTIONS = ['いま、どんな仕事を、どんな人たちで続けていますか', '「人が続くようになった」と感じたのは、いつ、何がきっかけでしたか',
             'うまくいかなかったことは何ですか。そこから何を変えましたか', '社員一人ひとりと話す場を、どう続けていますか',
             '採用・定着・育成で、会社の中で回るようになったことは何ですか']
# 社会保険労務士・コンサルタントなど、中小企業の人的資本経営を支える方へ
QUESTIONS_PRO = ['顧問先の中小企業から、人のことでいちばん多く受ける相談は何ですか', '人的資本経営と聞いて、中小企業の経営者はどう受け止めていますか',
                 '制度を作ったあと、会社の中で続いている例と、止まってしまう例の違いは何ですか', '社員の状態を、何かで測っている顧問先はありますか',
                 'これから人的資本経営を始める会社に、最初に何をすすめますか']
CSS = '''
<style>
/* メディアだけの色（会社のロゴ・メニュー・フッターは元の色のまま） */
.m-hero,section,.art{--navy:#111214;--accent:#111214;--accent-soft:#F2EFE6;--soft:#F2EFE6;--line:#D9D9D2;--ink:#111214;--muted:#55565A;color:var(--ink)}
body,.art{background:#FAFAF7} footer.site{background:#fff}
section:not(.soft){background:#FAFAF7}
.art a{text-decoration-thickness:2px;text-decoration-color:#A9C41B;text-underline-offset:3px}
.m-sec h2,.art h2,section.soft h2{border-left-color:#C6E22E!important}
.m-steps li{border-top-color:#C6E22E!important}
section .btn-primary{background:#111214;border-color:#111214;color:#fff}
section a:not(.btn):not(.m-card),.art a{color:#111214}
.m-hero{background:#111214;padding:34px 0 30px} .m-hero .wrap{display:flex;align-items:end;justify-content:space-between;gap:28px;flex-wrap:wrap}
.m-hero h1{font-size:clamp(36px,5vw,54px);letter-spacing:.03em;white-space:nowrap;margin:0;line-height:1.2}
.m-hero,.m-hero h1,.m-hero p{color:#fff} .m-hero .sub{font:700 21px "Noto Serif JP",serif;color:#C6E22E;letter-spacing:.16em}
.m-hero .tag{font-size:16px;font-weight:700;margin-top:6px} .m-hero .btn-primary{background:#C6E22E;border-color:#C6E22E;color:#111214}
.fig{display:block;width:100%;height:auto;border-radius:6px;margin:8px 0 28px}
.m-card .pic svg{display:block;width:100%;height:100%} .m-card .pic{position:relative} .m-top .m-card .pic .num,.m-card .pic .num{position:absolute;inset:0 0 auto auto;width:auto!important;height:auto!important;background:#111214;color:#fff;font:700 22px/1 "Noto Serif JP",serif;padding:8px 11px;border-radius:0 0 0 6px} .m-card .pic .num i{font-style:normal;font-size:13px;color:#C6E22E;margin-left:1px}
.m-own{display:flex;align-items:center;gap:12px;margin-bottom:12px;font-size:14px;font-weight:700;flex-wrap:wrap} .m-own img{display:block;height:30px;width:auto;background:#fff;border-radius:4px;padding:5px 10px;box-sizing:content-box}
.m-own a{color:#fff} .m-band .wrap{display:flex;align-items:center;justify-content:space-between;gap:10px 24px;flex-wrap:wrap} .m-band .m-own{margin:0;font-size:13px} .m-band .m-own img{height:22px;padding:4px 8px}
.m-ans{background:#fff;border:1px solid #D9D9D2;border-top:4px solid #C6E22E;border-radius:6px;padding:18px 22px;margin:0 0 30px} .m-ans b{color:#111214} .m-ans ul{padding-left:1.3em;margin-top:6px} .m-ans li{margin-bottom:4px}
.m-tbl{width:100%;min-width:0 !important;border-collapse:collapse;background:#fff;margin:8px 0 14px;font-size:15px} .m-tbl th,.m-tbl td{border:1px solid #D9D9D2;padding:8px 12px;text-align:left;white-space:normal} .m-tbl thead th{background:#111214;color:#fff} .m-tbl td.n{text-align:right;font-variant-numeric:tabular-nums} .m-scroll{overflow-x:auto}
.m-faq h3{font-size:17px;margin:22px 0 4px} .m-formula{background:#111214;color:#fff;border-radius:6px;padding:20px;text-align:center;font-weight:700;margin-bottom:22px}
.m-rel{margin-top:44px} .m-rel ul{padding-left:1.2em} .m-rel li{margin-bottom:8px}
.m-pub{display:flex;gap:20px;align-items:center;background:#fff;border:1px solid #D9D9D2;border-radius:8px;padding:18px 20px;margin-top:28px;font-size:14px} .m-pub img{width:120px;height:auto;flex:none}
.m-by{display:flex;align-items:center;gap:20px;margin-top:40px;border-top:1px solid var(--line);padding-top:24px;font-size:14px} .m-by img{width:112px;height:112px;border-radius:50%;object-fit:cover;flex:none} .m-by b{font-size:18px}
.m-ask{display:grid;grid-template-columns:7fr 5fr;gap:36px;align-items:center;margin-top:34px} .m-ask img{margin:0}
.m-sec{padding:36px 0 0} .m-sec h2{font-size:21px;margin-bottom:16px;padding-left:14px}
.m-top{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr);gap:22px} .m-side{display:grid;gap:18px;grid-template-rows:repeat(3,1fr)} .m-side .m-card{flex-direction:row;align-items:stretch} .m-side .pic{width:53%;aspect-ratio:auto;min-height:118px;border-bottom:0;border-right:1px solid #D9D9D2;position:relative} .m-side .pic>*{position:absolute;inset:0} .m-side .t{flex:1;min-width:0;padding:12px 14px;align-self:center} .m-side h3{font-size:15.5px;margin-top:6px}
.m-grid{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:20px}
.m-card{display:flex;flex-direction:column;text-decoration:none;color:var(--ink);background:#fff;border:1px solid #D9D9D2;border-radius:6px;overflow:hidden;transition:box-shadow .2s}
.m-card:hover{box-shadow:0 10px 28px rgba(36,34,31,.16)} .m-card:hover h3{text-decoration:underline;text-underline-offset:4px}
.m-card .pic{aspect-ratio:16/9;overflow:hidden;flex:none;background:var(--accent-soft);border-bottom:1px solid #D9D9D2} .m-card .pic img{display:block;width:100%;height:100%;object-fit:cover}
.m-card .t{padding:16px 18px 18px} .m-card small{font-size:12.5px;color:var(--muted);display:flex;align-items:center;gap:10px;flex-wrap:wrap}
.m-card small b{background:#C6E22E;color:#111214;padding:1px 10px;border-radius:3px;font-size:12px}
.m-card h3{font-size:17px;line-height:1.55;margin:9px 0 0} .m-card p{display:none}
.m-card.lead{margin:0} .m-card.lead .t{padding:20px 24px 24px} .m-card.lead h3{font-size:24px;margin-top:10px} .m-card.lead p{display:block;font-size:15px;color:var(--muted);margin-top:8px}
.m-card.call{background:#111214;border-color:#111214} .m-card.call .pic{border-color:#111214} .m-card.call h3{color:#fff} .m-card.call small{color:#C6E22E;font-weight:700}
.m-steps{counter-reset:s;list-style:none;display:grid;grid-template-columns:repeat(4,1fr);gap:18px;margin-top:20px}
.m-steps li{counter-increment:s;border-top:4px solid var(--accent);background:#fff;padding:16px;font-size:14.5px}
.m-steps li::before{content:counter(s);display:block;font:700 26px "Noto Serif JP",serif;color:var(--accent)}
.m-steps b{display:block;color:var(--navy);font-size:16px}
.m-q{padding-left:1.4em;margin-top:8px} .m-q li{margin-bottom:8px}
.m-band{background:#111214;padding:16px 0} .m-band a{color:#fff;text-decoration:none;display:inline-flex;align-items:baseline;gap:14px;font:700 22px "Noto Serif JP",serif;letter-spacing:.03em} .m-band span{font-size:15px;color:#C6E22E;letter-spacing:.14em}
.art{padding:52px 0 72px} .art h1{font-size:clamp(25px,3.6vw,36px);margin:6px 0 24px} .art h2{margin:44px 0 14px;border-left:5px solid var(--accent);padding-left:16px} .art p{margin-bottom:18px}
.bars{width:100%;height:auto;margin:8px 0}
.m-semi{background:#111214;color:#fff;border-radius:8px;padding:22px 24px;margin-top:40px} .m-semi b{font-size:18px;color:#C6E22E} .m-semi p{color:#fff;font-size:14.5px;margin:8px 0 14px} .m-semi .btn-primary{background:#C6E22E!important;border-color:#C6E22E!important;color:#111214!important}
.m-note{background:var(--soft);border:1px solid var(--line);border-radius:8px;padding:18px 20px;font-size:14px;margin-top:40px}
@media(max-width:860px){.m-top{grid-template-columns:minmax(0,1fr)}.m-grid{grid-template-columns:1fr 1fr}.m-steps{grid-template-columns:1fr 1fr}}
@media(max-width:700px){.m-side .pic img[src*=editor]{object-position:86% 50%}.m-card .pic .num{font-size:17px;padding:6px 8px}.m-ask,.m-grid{grid-template-columns:minmax(0,1fr)}.m-card.lead .t{padding:18px}.m-card.lead h3{font-size:21px}.m-side .pic{width:44%}.m-band .m-own span{letter-spacing:0}.m-side h3{font-size:14.5px}.m-pub{flex-direction:column;align-items:flex-start}.m-tbl{font-size:13.5px}.m-tbl th,.m-tbl td{padding:7px 8px}}
@media(max-width:480px){.m-steps{grid-template-columns:1fr}}
/* 2026-12-02 テーマの切り替えと記事の検索 */
.m-card small i{font-style:normal;font-size:12px;border:1px solid #D9D9D2;padding:0 8px;border-radius:3px;color:#55565A}
.m-find{background:#fff;border-bottom:1px solid #D9D9D2;padding:16px 0} .m-find .wrap{display:flex;align-items:center;justify-content:space-between;gap:12px 20px;flex-wrap:wrap}
.m-chips{display:flex;gap:8px;flex-wrap:wrap} .m-chips button{font:700 14px "Noto Sans JP",sans-serif;background:#fff;color:#111214;border:1px solid #111214;border-radius:999px;padding:7px 16px;cursor:pointer} .m-chips button small{font-weight:400;color:#55565A;margin-left:4px}
.m-chips button[aria-pressed=true]{background:#111214;color:#fff} .m-chips button[aria-pressed=true] small{color:#C6E22E}
.m-sf{display:flex;align-items:center;border:1px solid #111214;border-radius:999px;background:#fff;padding:0 6px 0 16px;min-width:260px;margin:0} .m-sf input{border:0;outline:0;background:transparent;font:16px "Noto Sans JP",sans-serif;padding:9px 0;flex:1;min-width:0;color:#111214;box-shadow:none}
.m-sf button{border:0;background:#111214;color:#fff;border-radius:999px;font:700 13px "Noto Sans JP",sans-serif;padding:6px 14px;cursor:pointer;flex:none}
.m-band .m-sf{min-width:0;border-color:#fff;background:transparent} .m-band .m-sf input{color:#fff;font-size:14px;padding:6px 0;width:150px} .m-band .m-sf input::placeholder{color:#B9BAB5} .m-band .m-sf button{background:#C6E22E;color:#111214}
#m-res .m-card p{display:block;font-size:14px;color:#55565A;margin-top:6px} #m-res .hit{font-size:13.5px;color:#55565A;margin-top:6px;display:block} #m-res mark{background:#E9F5B5;color:inherit}
.m-res-h{display:flex;align-items:baseline;justify-content:space-between;gap:12px;flex-wrap:wrap} .m-res-h a{font-size:14px;cursor:pointer} .m-none{background:#fff;border:1px solid #D9D9D2;border-radius:6px;padding:24px}
.art .m-th{margin-top:6px} .art .m-th a{display:inline-block;font-size:12.5px;border:1px solid #111214;border-radius:999px;padding:1px 10px;margin-right:6px;text-decoration:none}
@media(max-width:700px){.m-sf{min-width:0;width:100%}.m-band .m-sf{width:100%}.m-band .m-sf input{width:auto}}
</style>'''
MAIL = 'mailto:miho.shinohe@remenow.com?subject=%E5%8F%96%E6%9D%90%E3%81%AB%E3%81%A4%E3%81%84%E3%81%A6'  # 件名「取材について」
# 厚生労働省 令和7(2025)年雇用動向調査結果の概況 表4-2「計」の離職率（2026-11-24 に PDF と照合）
DATA = [('宿泊・飲食', 23.7), ('サービス業（その他）', 21.2), ('生活関連・娯楽', 20.1), ('教育・学習支援', 15.1), ('医療・福祉', 14.3),
        ('不動産・物品賃貸', 12.1), ('卸売・小売', 11.9), ('学術・専門技術', 11.7), ('情報通信', 10.4), ('鉱業・採石', 10.2), ('製造', 9.8),
        ('運輸・郵便', 9.0), ('電気・ガス・水道', 8.8), ('建設', 8.7), ('複合サービス', 8.6), ('金融・保険', 6.6)]


def bars():
    row, x0, k = 30, 190, 17
    o = ''
    for i, (n, v) in enumerate(DATA):
        y = i * row + 6
        c = '#C6E22E' if v > 13.7 else '#111214'
        o += (f'<text x="{x0-10}" y="{y+16}" text-anchor="end" font-size="14" fill="#111214">{n}</text>'
              f'<rect x="{x0}" y="{y}" width="{v*k:.1f}" height="21" rx="2" fill="{c}"/>'
              f'<text x="{x0+v*k+6:.1f}" y="{y+16}" font-size="14" font-weight="700" stroke="#FAFAF7" stroke-width="5" paint-order="stroke" fill="{'#111214' if v > 13.7 else '#111214'}">{v}%</text>')
    h = len(DATA) * row + 8
    ax = x0 + 13.7 * k
    return (f'<svg class="bars" viewBox="0 0 660 {h+26}" role="img" aria-label="16業種の離職率（2025年）">'
            f'<line x1="{ax}" x2="{ax}" y1="0" y2="{h}" stroke="#111214" stroke-dasharray="4 4"/>{o}'
            f'<text x="{ax}" y="{h+18}" text-anchor="middle" font-size="13" fill="#111214">全体 13.7%</text></svg>')


def number_pic(label, num, vals, hi, dark=True):
    """データ記事のカードの絵：小さめの数字と棒。vals=棒の値、hi(値)=ライム色にするか"""
    bg, fg, off = ('#111214', '#fff', '#7A7B7E') if dark else ('#F1FBD6', '#111214', '#B9BAB2')
    top, w = max(vals), 560 / len(vals)
    o = ''.join(f'<rect x="{120+i*w:.0f}" y="{400-v/top*190:.0f}" width="{w*.68:.0f}" height="{v/top*190:.0f}" fill="{("#C6E22E" if dark else "#C6E22E") if hi(v) else off}"/>' for i, v in enumerate(vals))
    return (f'<svg viewBox="0 0 800 450" preserveAspectRatio="xMidYMid meet" role="img" aria-label="{label} {num}%"><rect x="-400" y="-400" width="1600" height="1400" fill="{bg}"/>{o}'
            f'<line x1="120" x2="680" y1="400" y2="400" stroke="{fg}" stroke-width="3"/><text x="400" y="80" text-anchor="middle" font-size="31" font-weight="700" fill="{"#C6E22E" if dark else "#111214"}">{label}</text>'
            f'<text x="400" y="172" text-anchor="middle" font-size="86" font-weight="700" font-family="Noto Serif JP,serif" fill="{fg}">{num}<tspan font-size="48">%</tspan></text></svg>')


# 以下3つは 2026-11-24 に厚生労働省の PDF と照合
SIZE = [('5人未満', 61.3, 58.2), ('5～29人', 53.3, 50.6), ('30～99人', 45.5, 39.7), ('100～499人', 36.4, 31.7), ('500～999人', 29.4, 29.0), ('1,000人以上', 24.4, 24.2)]  # 規模, 高卒, 大卒
REASON = [('給料等収入が少なかった', 9.9, 8.6), ('職場の人間関係が好ましくなかった', 8.9, 11.5), ('労働時間、休日等の労働条件が悪かった', 8.5, 12.9), ('会社の将来が不安だった', 6.9, 4.3),
          ('会社都合', 5.3, 6.2), ('仕事の内容に興味を持てなかった', 5.2, 4.6), ('能力・個性・資格を生かせなかった', 5.2, 3.9)]  # 理由, 男, 女
SODAN = [('20～29歳', 98.6, 72.7), ('30～39歳', 96.8, 79.0), ('40～49歳', 94.0, 66.0), ('50～59歳', 95.4, 71.1), ('60歳以上', 88.1, 67.8)]  # 年代, 相談できる人がいる, うち実際に相談


# 2026-12-04 に厚生労働省「令和7年度雇用均等基本調査」（2026年7月31日公表）の PDF と照合
IKUKYU = [('500人以上', 93.6, 60.7), ('100～499人', 95.8, 54.6), ('30～99人', 93.6, 49.9), ('5～29人', 80.4, 42.9)]  # 事業所規模, 女性, 男性（第12表）
KIKAN = [('2週間未満', '20.9%', '1.2%'), ('2週間～1か月未満', '28.0%', '0.5%'), ('1か月～3か月未満', '30.3%', '1.4%'),
         ('3か月～12か月未満', '18.8%', '47.5%'), ('12か月以上', '2.1%', '49.1%')]  # 期間, 男性, 女性（第16表の区分を足し合わせた）


def pairbars(rows, la, lb, aria):
    """2本組の横棒（黒と、ライム）"""
    x0, top, rh = 270, max(max(r[1:]) for r in rows), 58
    k, o = 300 / top, f'<rect x="{x0}" y="4" width="14" height="14" fill="#111214"/><text x="{x0+20}" y="16" font-size="14">{la}</text><rect x="{x0+160}" y="4" width="14" height="14" fill="#C6E22E"/><text x="{x0+180}" y="16" font-size="14">{lb}</text>'
    for i, (n, a, b) in enumerate(rows):
        y = 32 + i * rh
        o += f'<text x="{x0-10}" y="{y+26}" text-anchor="end" font-size="14">{n}</text>'
        for q, (v, c, t) in enumerate([(a, '#111214', '#111214'), (b, '#C6E22E', '#111214')]):
            o += f'<rect x="{x0}" y="{y+q*21}" width="{v*k:.1f}" height="18" rx="2" fill="{c}"/><text x="{x0+v*k+6:.1f}" y="{y+q*21+14}" font-size="14" font-weight="700" fill="{t}">{v}%</text>'
    return f'<svg class="bars" viewBox="0 0 660 {36+len(rows)*rh}" role="img" aria-label="{aria}" fill="#111214">{o}</svg>'


def table(heads, rows):
    return ('<div class="m-scroll"><table class="m-tbl"><thead><tr>' + ''.join(f'<th scope="col">{h}</th>' for h in heads) + '</tr></thead><tbody>' +
            ''.join('<tr>' + f'<th scope="row">{r[0]}</th>' + ''.join(f'<td class="n">{c}</td>' for c in r[1:]) + '</tr>' for r in rows) + '</tbody></table></div>')


def ans(*li):
    return '<div class="m-ans"><b>この記事のまとめ</b><ul>' + ''.join(f'<li>{x}</li>' for x in li) + '</ul></div>'


KAKOU = '2026年11月24日に利用）を株式会社リミーが加工して作成。'
ART = {}
ART['rishokuritsu-2025'] = f'''
{ans('2025年（令和7年）の離職率は、全体で<strong>13.7%</strong>（前年14.2%）', 'いちばん高いのは宿泊・飲食の<strong>23.7%</strong>、いちばん低いのは金融・保険の<strong>6.6%</strong>', '3倍以上の差がありますが、平均だけでは自社が次に何を変えるかは分かりません')}
<p>2025年の1年間に会社を離れた人の数は、年初に働いていた人の数の<strong>13.7%</strong>にあたります。前の年の14.2%から0.5ポイント下がりました。</p>
<h2>業種別の離職率。3倍以上の差があります</h2>
{bars()}
<p class="src">出典：厚生労働省「<a href="https://www.mhlw.go.jp/toukei/itiran/roudou/koyou/doukou/26-2/dl/gaikyou.pdf" target="_blank" rel="noopener">令和7（2025）年雇用動向調査結果の概況</a>」表4-2（パートタイムを含む常用労働者の計、2026年11月24日に利用）を株式会社リミーが加工して作成。業種名を短くし、離職率の高い順に並べてグラフにしました。全体より高い業種をライム色、低い業種を黒で示しました。</p>
<h2>16業種の離職率の一覧（2025年）</h2>
{table(['業種', '離職率'], [(f'{k+1}　{n}', f'{v}%') for k, (n, v) in enumerate(DATA)])}
<p>いちばん高い「宿泊・飲食」は23.7%、いちばん低い「金融・保険」は6.6%。パートで働く人の割合も業種によって違うので、この差がそのまま職場の良し悪しを表すわけではありません。</p>
<h2>平均は、自分の会社の答えにはなりません</h2>
<p>13.7%という数字は、自社がどのあたりかを知るには役に立ちます。けれども、次に何を変えるかは教えてくれません。それを知っているのは、同じ業種で実際に人が続いている会社です。</p>
<p>だからこのメディアでは、数字を入口にして、現場で何をしてきたのかを一社ずつ聞いていきます。</p>'''
ART['hajimeru-riyu'] = '''
<img class="fig" src="assets/wwl_editor.webp" width="1200" height="675" alt="編集長 四戸美穂">
<p>51歳で、もう一度採用市場に立ちました。そのとき見えたのは、入社した後の支えが設計されていない会社の多さです。力を発揮できるかどうかが、上司の勘や相性で決まっていました。</p>
<p>これは個人の問題ではありません。仕組みの問題です。</p>
<h2>続いている会社には、理由がある</h2>
<p>人が辞めた話は、よく語られます。退職の理由も調べられています。一方で、人が続いている会社が何をしてきたのかは、当たり前の毎日に埋もれて、外にはなかなか出てきません。</p>
<p>続いている理由は、立派な制度とは限らないはずです。朝の声のかけ方かもしれないし、仕事の渡し方かもしれない。やめてみたことかもしれません。そこを聞きたいと思いました。</p>
<h2>人は、コストではなく投資</h2>
<p>私は会社員として、測って、決めて、動いて、また測るという型で現場の数字を動かしてきました。人への投資も同じで、何をしたら何が変わったのかが分かれば、ほかの会社でも試せます。</p>
<p>うまくいった話だけでなく、失敗して変えた話も載せます。読んだ方が、明日一つ試せるものにします。</p>
<div class="m-by"><img src="assets/wws_miho.webp" width="240" height="240" alt="四戸美穂"><div><b>四戸 美穂</b><br>WHY WE STAY 編集長／株式会社リミー CEO &amp; Founder</div></div>'''


ART['shinsotsu-3nen'] = f'''
{ans('2023年3月卒の3年以内離職率は、大卒<strong>31.2%</strong>、高卒<strong>36.9%</strong>', '前の年の卒業者より、大卒は2.6ポイント、高卒は1.0ポイント下がった', '大卒では、5人未満の事業所が<strong>58.2%</strong>、1,000人以上が<strong>24.2%</strong>')}
<p>厚生労働省は2026年10月23日、2023年（令和5年）3月に学校を卒業して就職した人の離職状況を公表しました。大卒で31.2%、高卒で36.9%の人が、就職から3年以内に最初の職場を離れています。</p>
<h2>会社の規模が小さいほど、高くなっています</h2>
{pairbars(SIZE, '高卒', '大卒', '事業所規模別の新卒3年以内離職率')}
<p class="src">出典：厚生労働省「<a href="https://www.mhlw.go.jp/content/001757256.pdf" target="_blank" rel="noopener">新規学卒就職者の離職状況（令和5年3月卒業者）</a>」（2026年10月23日公表、{KAKOU}事業所規模別の数字をグラフと表にしました。</p>
{table(['事業所の規模', '高卒', '大卒'], [(n, f'{a}%', f'{b}%') for n, a, b in SIZE])}
<p>ただし、この数字は「規模が小さいから辞める」と示したものではありません。業種の違いや、教える人の数の違いなども混ざっています。</p>
<h2>3年以内離職率が高い業種</h2>
{table(['大卒の上位5業種', '離職率'], [('宿泊業、飲食サービス業', '49.9%'), ('生活関連サービス業、娯楽業', '49.8%'), ('教育、学習支援業', '42.3%'), ('医療、福祉', '39.1%'), ('小売業', '38.1%')])}
<p class="src">出典は上と同じ（「その他」を除く上位5業種）。</p>
<h2>数字の見方で、気をつけたいこと</h2>
<p>この調査は、雇用保険の加入の記録をもとに、新卒と推定される人を数えています。離職の理由や、辞めた後にどうしているかは問いません。ですから、前向きな転職も、続けられずに辞めた場合も、同じ1人として入っています。</p>
<h2>自社で見るなら、3年を待たない</h2>
<p>3年以内離職率は、分かったときには3年がたっています。自社では、入社1か月、3か月、6か月といった短い区切りで、本人の様子を見ておくと、変えられることが残っているうちに動けます。面談で聞くことは「<a href="media/nyusha-90nichi/">入社後3か月の面談で、何を聞くか</a>」にまとめました。</p>'''
ART['yameru-riyu'] = f'''
{ans('定年や「その他」などを除くと、男性は「給料等収入が少なかった」<strong>9.9%</strong>、女性は「労働時間、休日等の労働条件が悪かった」<strong>12.9%</strong>が最も多い', '「職場の人間関係が好ましくなかった」は男性8.9%、女性11.5%', '「その他の個人的理由」が男性16.8%、女性23.8%あり、理由の一部は調査からは見えない')}
<p>2025年に転職して新しい会社に入った人に、前の会社を辞めた理由を聞いた国の調査があります。「その他の個人的理由」「その他の理由」と、「定年・契約期間の満了」を除いて並べました。</p>
<h2>前の仕事を辞めた理由（男女別）</h2>
{pairbars(REASON, '男性', '女性', '転職した人が前職を辞めた理由')}
<p class="src">出典：厚生労働省「<a href="https://www.mhlw.go.jp/toukei/itiran/roudou/koyou/doukou/26-2/dl/gaikyou.pdf" target="_blank" rel="noopener">令和7（2025）年雇用動向調査結果の概況</a>」表5（{KAKOU}男性の割合が高い順に並べました。「結婚」「出産・育児」「介護・看護」と、上に書いた3つの理由は載せていません。前職があり、調査のときに在籍していた転職入職者の割合です。</p>
{table(['辞めた理由', '男性', '女性'], [(n, f'{a}%', f'{b}%') for n, a, b in REASON])}
<h2>いちばん多いのは「その他の個人的理由」</h2>
<p>実は、すべての選択肢の中で最も多いのは「その他の個人的理由」で、男性16.8%、女性23.8%です。中身はこの調査では分かりません。</p>
<p>会社に伝えられる退職の理由も、同じかもしれません。「一身上の都合」と書かれていたとき、その手前に何があったのかは、辞める話が出る前に聞いていないと分かりません。</p>
<h2>辞めた理由を、続く理由に置き換えてみる</h2>
<p>辞めた理由の一覧は、職場を点検するときの項目として使えます。たとえば、次のように言い換えて自社に当てはめてみます。</p>
<ul class="m-q"><li>収入：給料の決まり方を、本人に説明できているか</li><li>労働条件：休みの取りやすさは、部署によって違っていないか</li><li>人間関係：困ったときに、直属の上司のほかに話せる人がいるか</li><li>将来：会社がこれからどうするかを、社員が自分の言葉で言えるか</li><li>仕事の内容：任せた仕事の意味を、渡すときに伝えているか</li></ul>'''
ART['sodan'] = f'''
{ans('仕事のストレスを相談できる人がいる人は<strong>94.8%</strong>', 'そのうち、実際に相談したことがある人は<strong>71.2%</strong>（前年74.7%）、相談したことはない人は9.5%、残りは不明', '相談した相手は家族・友人68.3%、上司56.6%、同僚53.8%（複数回答）')}
<p>仕事や職業生活について、強い不安や悩み、ストレスと感じる事柄がある人は67.5%。厚生労働省の2025年の調査の結果です。内容は「仕事の量」と「仕事の失敗、責任の発生等」がともに39.5%で最も多く、「対人関係（セクハラ・パワハラを含む）」が32.9%で続きます（主なもの3つ以内）。</p>
<h2>相談できる人がいることと、相談することは別</h2>
{pairbars(SODAN, '相談できる人がいる', 'うち実際に相談した', '年代別の相談できる人の有無と実際の相談')}
<p class="src">出典：厚生労働省「<a href="https://www.mhlw.go.jp/toukei/list/dl/r07-46-50_gaikyo.pdf" target="_blank" rel="noopener">令和7（2025）年労働安全衛生調査（実態調査）の概況</a>」第17表～第19表（{KAKOU}年代別の数字から20歳未満を除いて示しました。「うち実際に相談した」は、相談できる人がいる人を100とした割合です。</p>
{table(['年代', '相談できる人がいる', 'うち実際に相談した'], [(n, f'{a}%', f'{b}%') for n, a, b in SODAN])}
<p>相談できる人がいる人を100とすると、実際に相談した人の割合は、示した年代の中では30代が79.0%で最も高く、40代が66.0%で最も低くなっています。ただし、相談したかどうかが不明の人も含まれるので、残りの全員が相談していないという意味ではありません。</p>
<h2>相談した相手は、家族・友人が最も多い</h2>
{table(['実際に相談した相手', '合計', '男性', '女性'], [('家族・友人', '68.3%', '63.3%', '73.7%'), ('上司', '56.6%', '58.9%', '54.2%'), ('同僚', '53.8%', '49.0%', '58.9%')])}
<p class="src">出典は上と同じ（複数回答、実際に相談したことがある人を100とした割合）。</p>
<h2>「何かあったら言って」を、予定に変える</h2>
<p>この調査からは、相談しなかった理由は分かりません。困っていなかった人もいれば、言い出しにくかった人もいるはずです。</p>
<p>職場でできることの一つは、「何かあったら言って」と待つのをやめて、話す時間を先に予定に入れることです。困りごとがない日も同じ時間に話していれば、あるときに切り出しやすくなります。</p>'''
ART['nyusha-90nichi'] = f'''
{ans('1か月目は「困りごと」、2か月目は「手ごたえ」、3か月目は「これから」を聞く', '質問は全部しなくてよい。その日の様子を見て、2つか3つ選ぶ', '聞いたら、次の面談までに変えることを1つだけ決める')}
<p>新しく入った人との面談で、「どう？慣れた？」「はい、大丈夫です」で終わってしまう。そんなときに使える質問を、編集部で15個にまとめました。30分の面談を月に1回、3か月続けることを考えて並べています。</p>
<h2>1か月目：困りごとを聞く</h2>
<p>最初の月は、仕事の出来を見る前に、働くための土台がそろっているかを聞きます。</p>
<ol class="m-q"><li>入る前に思っていたことと、違っていたことはありますか</li><li>分からないことが出たとき、最初に誰に聞いていますか</li><li>仕事の道具や情報で、足りないものはありますか</li><li>一日の中で、手が止まってしまうのはどんなときですか</li><li>名前と顔が一致しない人は、まだいますか</li></ol>
<h2>2か月目：手ごたえを聞く</h2>
<p>慣れてきたころは、できるようになったことを本人の言葉にしてもらいます。</p>
<ol class="m-q"><li>先月はできなくて、今月はできたことは何ですか</li><li>自分の仕事が、誰の役に立っていると感じますか</li><li>もう少し詳しく教えてほしい仕事はどれですか</li><li>任される量は、多すぎますか。少なすぎますか</li><li>上司や先輩の伝え方で、助かったものはどれですか</li></ol>
<h2>3か月目：これからを聞く</h2>
<p>3か月目は、振り返りと、その先の話を半分ずつにします。</p>
<ol class="m-q"><li>3か月前の自分に、ひとつ教えてあげるとしたら何ですか</li><li>得意なことで、まだ使えていないものはありますか</li><li>次の3か月で、やってみたい仕事は何ですか</li><li>新しい人がまた入るとしたら、会社は何を変えたらよいですか</li><li>私（上司）に、続けてほしいこと、やめてほしいことは何ですか</li></ol>
<h2>避けたい聞き方</h2>
{table(['こう聞くと、答えが閉じやすい', 'こう変える'], [('もう慣れましたか', 'まだ慣れないことは何ですか'), ('何か問題ありますか', '今週、手が止まったのはどこですか'), ('辞めたいと思っていませんか', 'このまま続けるのに、あると助かるものは何ですか')]).replace('<td class="n">','<td>')}
<h2>聞いた後に、すること</h2>
<p>面談でいちばん避けたいのは、聞いたまま何も変わらないことです。その場で、次の面談までに変えることを1つだけ決めます。会社がすることと、本人がすることを分けて書いておくと、次の回はその確認から始められます。</p>
<p>変えられないこともあります。そのときは、変えられない理由を伝えます。黙っているより、ずっと話しやすさが残ります。</p>'''
ART['rishokuritsu-keisan'] = f'''
{ans('国の調査の式は「<strong>1年間の離職者数 ÷ 年初の人数 × 100</strong>」', '年初50人、1年間に6人が離職なら、離職率は12.0%', '比べるときは、期間・数える人・分母をそろえる')}
<h2>離職率の計算式</h2>
<p>厚生労働省の雇用動向調査では、次の式を使っています。</p>
<div class="m-formula">離職率（%）＝ 離職者数 ÷ 1月1日現在の常用労働者数 × 100</div>
<p class="src">出典：厚生労働省「<a href="https://www.mhlw.go.jp/toukei/itiran/roudou/koyou/doukou/26-2/dl/gaikyou.pdf" target="_blank" rel="noopener">令和7（2025）年雇用動向調査結果の概況</a>」用語の説明（2026年11月24日に利用）。</p>
<p>この調査の「離職者」には、退職した人と解雇された人のほか、他社への出向者・出向から戻る人も含まれます。同じ会社の中の別の事業所に移った人は含みません。</p>
<h2>計算の例</h2>
{table(['条件（例）', '計算', '離職率'], [('年初50人、1年間の離職6人', '6 ÷ 50 × 100', '12.0%'), ('年初20人、1年間の離職3人', '3 ÷ 20 × 100', '15.0%'), ('年初8人、1年間の離職1人', '1 ÷ 8 × 100', '12.5%')])}
<p>人数が少ない会社では、1人の離職で数字が大きく動きます。8人の会社なら1人で12.5%です。割合だけで良い悪いを決めず、人数も並べて書いておくと読み違えません。</p>
<h2>自社で出すときの3つの注意</h2>
<p><strong>1. 期間をそろえる。</strong>1年間の離職率と、入社3年以内の離職率は別の数字です。新卒の3年以内離職率は、同じ年に就職した人を3年間追いかけて数えます（<a href="media/shinsotsu-3nen/">新卒の3年以内離職率</a>）。</p>
<p><strong>2. 数える人をそろえる。</strong>雇用動向調査の13.7%には、パートで働く人も含まれます。正社員だけの自社の数字と、そのまま比べることはできません。</p>
<p><strong>3. 分母をそろえる。</strong>年初の人数で割るか、年の平均の人数で割るかで、答えは変わります。どちらで計算したかを、数字の横に書いておきます。</p>
<h2>離職率と定着率の違い</h2>
<p>定着率は、ある時点にいた人のうち、決めた期間の後も残っている人の割合です。同じ人たちを同じ期間で数えれば、離職率と足して100%になります。一方、上の式の離職者には、その年に入社してその年に辞めた人も入ります。そのため、100%から引いても定着率にはなりません。</p>
<h2>離職率は、結果の数字</h2>
<p>離職率が動くのは、人が辞めた後です。手を打つためには、その手前で、働く人の様子がどう変わっているかを見ておく必要があります。業種ごとの水準は「<a href="media/rishokuritsu-2025/">離職率が高い業種、低い業種</a>」で確かめられます。</p>'''


BASE = 'https://remenow.tokyo/'
OWN = '<p class="m-own"><img src="assets/logo_reme.png" alt="リミー（RE:Me）"><span>株式会社リミーが運営するメディア</span></p>'
# 2026-12-01 AIO/SEO：編集長（Person）と発行元（Organization）を機械に読める形で全ページに入れる。PERSON の @id は会社サイトと同じ
EDITOR = {**PERSON, 'jobTitle': ['代表取締役', f'{NAME} 編集長']}
TEAM = {'@type': 'Organization', '@id': BASE + 'media/#editorial', 'name': NAME + ' 編集部', 'url': BASE + 'media/', 'parentOrganization': {'@id': ORG['@id']}}
SITE = {'@type': 'WebSite', '@id': BASE + 'media/#website', 'name': NAME, 'alternateName': ['WHY WE STAY いる理由', SUB], 'url': BASE + 'media/', 'inLanguage': 'ja',
        'description': TAG, 'about': {'@type': 'Thing', 'name': '人的資本経営'}, 'audience': {'@type': 'BusinessAudience', 'name': '中小企業の経営者・人事担当者・社会保険労務士'},
        'publisher': {'@id': ORG['@id']}, 'editor': {'@id': PERSON['@id']}}


def iso(d):
    return d.replace('.', '-')


def out(slug, title, desc, body, graph=(), img='', date='', mod='', sec=''):
    path = 'media/' + (slug + '/' if slug else '')
    ld = json.dumps({'@context': 'https://schema.org', '@graph': [ORG, EDITOR, TEAM, SITE, *graph]}, ensure_ascii=False).replace('</', '<\\/')
    extra = CSS + f'\n<link rel="alternate" type="application/rss+xml" title="{NAME}" href="https://remenow.tokyo/media/feed.xml">\n<script type="application/ld+json">{ld}</script>'
    h = head(title, desc, path, extra).replace('content="リミー">', f'content="{NAME}｜株式会社リミー">')
    if slug:
        h = h.replace('<meta property="og:type" content="website">', f'<meta property="og:type" content="article">\n<meta property="article:published_time" content="{date}">'
                      f'\n<meta property="article:modified_time" content="{mod or date}">\n<meta property="article:section" content="{sec}">\n<meta name="author" content="{NAME} 編集部（株式会社リミー）">')
    if img:
        h = h.replace(BASE + 'ogp.jpg', img)
    html = h + NAV + body + FOOTER
    # 1〜2階層下のページなので、相対リンクをサイト直下から始める
    html = re.sub(r'(href|src)="(?!https?:|mailto:|#|/)', lambda m: m.group(1) + '="/', html)
    d = os.path.join(ROOT, path)
    os.makedirs(d, exist_ok=True)
    with open(os.path.join(d, 'index.html'), 'w', encoding='utf-8') as f:
        f.write(html)
    print('wrote', path)


def card(slug, cat, date, title, desc, pic, cls='', th=()):
    tg = ''.join(f'<i>{TN[t]}</i>' for t in th)
    return (f'<a class="m-card{cls}" href="media/{slug}/" data-slug="{slug}" data-th="{" ".join(th)}"><div class="pic">{pic}</div><div class="t"><small><b>{cat}</b>{tg}<time datetime="{iso(date)}">{date}</time></small>'
            f'<h3>{title}</h3><p>{desc}</p></div></a>')


SF = '<form class="m-sf" action="/media/" role="search"><input type="search" name="q" placeholder="記事を検索（例：離職率）" aria-label="記事を検索" autocomplete="off"><button>検索</button></form>'
AI_NOTE = '<p class="src">記事の写真は、AIで作成したイメージです。</p>'
# コラム記事の下に出す説明会の案内（取材記事には出さない）
SEMI = (f'<div class="m-semi"><b>中小企業のための、自走する人的資本経営のはじめ方</b>'
        f'<p>何から始めればいいか。社員一人ひとりとの対話から始める進め方を、30分の無料相談（オンライン）でお話ししています。中小企業の経営者・人事の方が対象です。</p>'
        f'<a class="btn btn-primary" href="{SEMINAR_URL}">無料相談を予約する</a></div>')

SHISHIN = 'https://www.cas.go.jp/jp/seisaku/nipponseichosenryaku/hizaimu/pdf/2026/shishin.pdf'
HIZAIMU = 'https://www.cas.go.jp/jp/seisaku/nipponseichosenryaku/hizaimu/index.html'
# 2026-12-02 原本（人的資本可視化指針（改訂版）20ページ）と照合して書いた
ART['kashika-shishin-2026'] = f'''
{ans('2026年3月23日、内閣官房・金融庁・経済産業省が「人的資本可視化指針」の<strong>改訂版</strong>を公表（初版は2022年8月）', '大きく変わったのは、<strong>経営戦略と人材戦略をどうつなぐか</strong>の手順が書かれたこと', '上場していない中小企業に直接の義務はない。それでも「13ページの3つのステップ」と「従業員との対話」の箇所は、規模に関係なく使える')}
<p>2026年3月23日、内閣官房・金融庁・経済産業省は「人的資本可視化指針（改訂版）」を公表しました。2022年8月に出た初版を、3年7か月ぶりに書き直したものです。本紙は20ページで、別紙と付録①〜③が付いています。</p>
<p>「上場企業の話でしょう」と思われるかもしれません。半分はその通りです。ただ、改訂版は冒頭で、<strong>企業規模に関わらず</strong>様々な企業に向けたガイダンスだと書いています。中小企業の経営者が読むなら、どこを読めばいいのかをまとめました。</p>
<h2>何が変わったのか</h2>
<p>指針によると、初版は人的資本を「見える化」する大切さや方法を多く書いた一方で、経営戦略と人材戦略のつながりについては「重要性の指摘にとどまり、具体的な考え方やステップに関する記述は限定的」でした。改訂版は、この部分を書き足しています。</p>
{table(['', '初版（2022年8月）', '改訂版（2026年3月）'], [('経営戦略と人材戦略', '大切だと指摘', '考え方と検討の手順を示す'), ('見方', '—', '「人的資本への依存・影響」「人的資本関連のリスク・機会」の2つ'), ('国際基準', '—', 'ISSB 基準などを踏まえ、4つの要素（ガバナンス、戦略、リスク管理、指標及び目標）との関係を整理'), ('指標', '開示事項の例を整理', '人材戦略とつながった、自社固有の指標を求める')]).replace('<td class="n">','<td>')}
<p class="src">出典：内閣官房・金融庁・経済産業省「<a href="{SHISHIN}" target="_blank" rel="noopener">人的資本可視化指針（改訂版）</a>」（2026年3月23日、2026年12月2日に利用）の「はじめに」と2章をもとに、株式会社リミーが表にまとめました。</p>
<p>あわせて、上場会社などが出す有価証券報告書のルール（企業内容等の開示に関する内閣府令など）も改正され、2026年3月期から、企業戦略と関連付けた人材戦略や、それを踏まえた従業員給与等の決定方針などを書くことになりました。改訂版の背景には、この流れがあります。</p>
<h2>中小企業には、義務はあるのか</h2>
<p>指針は法令ではなく、考え方を示した手引きです。有価証券報告書での記載が求められるのは上場会社などで、上場していない中小企業に直接の義務はありません。</p>
<p>一方で、指針は投資家だけでなく、<strong>労働市場</strong>、つまり就職を考える学生、転職を考える人、そして今いる社員も、会社の人への投資に関心を持っていると書いています。働く環境や社風に加えて、「経営戦略と人材戦略が連動しているか」にも強い関心があるという調査も引いています。採用と定着に悩む中小企業にとっては、こちらの方が身近な話です。</p>
<h2>読むならここ。13ページの3つのステップ</h2>
<p>改訂版の13ページに、経営戦略とつながった人材戦略を考える手順が3つにまとめられています。言葉を少しやさしくして並べます。</p>
<ol class="m-q"><li><strong>あるべき組織・人材の姿を決める</strong>：事業の拡大や収益の向上など、経営で大事なことのうち、人にかかわる部分を見つけ、どんな力を持つ人がどれだけ要るか、その力をどう発揮してもらうか、それを支える土台はどうあるべきかを整理する</li><li><strong>今との差を埋める手を整理する</strong>：あるべき姿と今の姿を比べ、差を埋めるための行動や人事の取り組みを書き出す</li><li><strong>優先順位と時間軸をつける</strong>：やったときに得られる効果と、やらなかったときに経営に起きるリスクを見て、どれから手をつけるかと、経営の計画に合わせた期間を決める</li></ol>
<p class="src">出典：同上「2.2.1 経営戦略と連動した人材戦略の策定はどう進めるべきか」（13ページ）を株式会社リミーが要約。</p>
<p>大企業向けの例として、指針は事業セグメントや地域ごとに考えることも勧めていますが、社員数十人の会社なら、会社全体で1枚にまとめれば足ります。たとえば「3年後に店舗を1つ増やす」なら、店長を任せられる人があと何人要るか、今何人いるか、その差をどう埋めるか、という順で考えます。</p>
<h2>もう一つの読みどころ。従業員との対話</h2>
<p>同じ節の中で、指針は「経営層のコミットメントや従業員との対話が必要不可欠」と書いています。経営トップが自ら発信し、対話すること。人への投資や人材戦略を、会社の目指す姿や価値観と一緒に伝え、社員の共感を深めること。</p>
<p>中小企業は、社長と社員の距離が近いのが強みです。大企業が仕組みを作って進めることを、毎日の会話の中でできる場合もあります。ただし「話しているつもり」と「伝わっている」は別です。伝わったかどうかを、何かで確かめておく必要があります。</p>
<h2>数字は、自社の戦略から選ぶ</h2>
<p>指針は、比べられる数字だけでは会社の戦略は表せないとして、自社に固有の指標を使うことも勧めています。中小企業なら、まずは手元で出せる数字からで十分です。離職率は計算方法をそろえれば毎年追えますし（<a href="media/rishokuritsu-keisan/">離職率の計算方法</a>）、業種の平均と比べることもできます（<a href="media/rishokuritsu-2025/">業種別の離職率</a>）。</p>
<p>大切なのは、数字を先に決めるのではなく、上の3つのステップで決めた「あるべき姿」に近づいているかを測るために選ぶことです。指針も、可視化は社内で議論しながら<strong>段階的に充実させていく</strong>ものだと書いています。</p>
<h2>原本を読むときは</h2>
<p>改訂版は、<a href="{HIZAIMU}" target="_blank" rel="noopener">内閣官房の非財務情報可視化研究会のページ</a>から読めます。最初に「はじめに」（1〜2ページ）と13〜14ページを読むと、全体の狙いがつかめます。別紙は投資家向けの書き方の整理なので、上場の予定がなければ後回しで構いません。</p>'''

KINTO = 'https://www.mhlw.go.jp/toukei/list/dl/71-r07/06.pdf'
ART['ikukyu-2025'] = f'''
{ans('令和7年度の育児休業取得率は、男性<strong>50.9%</strong>（前年度40.5%）、女性<strong>88.3%</strong>（同86.6%）', '男性は、事業所の規模が小さいほど低い。500人以上は<strong>60.7%</strong>、5～29人は<strong>42.9%</strong>', '取った期間は、男性は「1か月～3か月未満」30.3%が最多。女性は10か月以上が大半で、男女の差は取得率より期間に大きく出ている')}
<p>厚生労働省は2026年7月31日、「令和7年度雇用均等基本調査」の結果を公表しました。配偶者が出産した男性のうち、育児休業を始めた人の割合は<strong>50.9%</strong>。前の年度の40.5%から10.4ポイント上がり、半分を超えました。女性は88.3%です。</p>
<p>ここでいう取得率は、令和5年10月1日から令和6年9月30日までに本人または配偶者が出産した人のうち、令和7年10月1日までに育児休業を始めた人（申し出た人を含む）の割合です。男性には「産後パパ育休」も含まれます。</p>
<h2>事業所の規模が小さいほど、男性の取得率は低い</h2>
{pairbars(IKUKYU, '女性', '男性', '事業所規模別の育児休業取得率（令和7年度）')}
<p class="src">出典：厚生労働省「<a href="{KINTO}" target="_blank" rel="noopener">令和7年度雇用均等基本調査</a>」（2026年7月31日公表、2026年12月4日に利用）事業所調査 付属統計表 第12表を株式会社リミーが加工して作成。常用労働者5人以上の事業所の数字を、規模の大きい順に並べました。</p>
{table(['事業所の規模', '女性', '男性'], [(n, f'{a}%', f'{b}%') for n, a, b in IKUKYU] + [('全体', '88.3%', '50.9%')])}
<p>男性では、500人以上の60.7%から、5～29人の42.9%まで、規模が小さくなるほど下がっています。女性も5～29人だけが80.4%と低めです。</p>
<p>ただ、この数字は「職場が小さいから取れない」と示したものではありません。業種の違いなども混ざっています。業種別に見ても、男性は不動産業、物品賃貸業の30.9%から、複合サービス事業の70.1%まで差があります。</p>
<h2>男女の差は、取得率より「期間」に出ている</h2>
{table(['取った期間', '男性', '女性'], KIKAN)}
<p class="src">出典：同上 第16表。令和6年4月1日から令和7年3月31日までに育児休業を終えて職場に戻った人の、休んだ期間の割合です（男性は産後パパ育休を含む）。株式会社リミーが期間の区分を足し合わせて作成しました。「不明」（男性0.1%、女性0.3%）は載せていないため、合計は100%になりません。</p>
<p>男性で最も多いのは「1か月～3か月未満」の30.3%、次が「2週間～1か月未満」の28.0%です。5日未満は6.8%でした。女性は「12か月～18か月未満」が31.4%、「10か月～12か月未満」が28.7%で、10か月以上が大半を占めます。</p>
<p>取る人の割合では男女の差が前年度より縮んだ一方で、休む長さはまだ大きく違います。なお、上の取得率とこの期間の表は、数えている人の時期が違うので、同じ人たちの数字ではありません。</p>
<h2>小さな職場で、休みを「急な話」にしない</h2>
<p>社員が10人、20人の職場では、1人が1か月休むと、仕事の回し方そのものが変わります。この調査からは、取らなかった人の理由は分かりません。けれども、言い出しにくさと、抜けたあとの段取りの心配は、どちらも小さな職場ほど重くなりやすいはずです。</p>
<p>職場でできることの一つは、休みを本人からの「お願い」で始めないことです。たとえば、ふだんの面談で「この半年で、仕事以外に予定していることはありますか」と聞いておく。休むことが分かったら、渡す仕事と、戻る時期の目安を、本人と一緒に書き出しておく。休みの話が早く出るほど、残る人の段取りも組みやすくなります。</p>
<p>制度の細かい決まりは、法律の改正で変わることがあります。自社の規程を見直すときは、厚生労働省の案内や、顧問の社会保険労務士に確かめてください。</p>
<h2>調査について</h2>
<p>雇用均等基本調査は、厚生労働省が毎年行っている調査です。令和7年度の事業所調査は、常用労働者5人以上の事業所6,300か所を対象に、令和7年10月1日時点の状況を聞き、3,291か所（52.2%）から回答を得ています。</p>'''


def plain(s):
    return re.sub(r'<[^>]+>', '', s).strip()


def sources(body):
    """本文の出典（国の一次資料へのリンク）を、そのまま citation にする。出典の文は本文の <p class="src"> が正"""
    seen, o = set(), []
    for u, n in re.findall(r'<a href="(https://www\.mhlw\.go\.jp/[^"]+)"[^>]*>([^<]+)</a>', body):
        if u not in seen:
            seen.add(u)
            o.append({'@type': 'CreativeWork', 'name': n, 'url': u, 'publisher': {'@type': 'GovernmentOrganization', 'name': '厚生労働省', 'url': 'https://www.mhlw.go.jp/'}})
    return o
    for u, n in re.findall(r'<a href="(https://www\.cas\.go\.jp/[^"]+\.pdf)"[^>]*>([^<]+)</a>', body):  # 2026-12-02 内閣官房の資料
        if u not in seen:
            seen.add(u)
            o.append({'@type': 'CreativeWork', 'name': n, 'url': u, 'publisher': {'@type': 'GovernmentOrganization', 'name': '内閣官房', 'url': 'https://www.cas.go.jp/'}})
    return o


def article(a, cat, body):
    url, pub = BASE + f"media/{a['slug']}/", iso(a['date'])
    mod = iso(a.get('upd', a['date']))
    og = BASE + f"assets/wws_og_{a['slug']}.jpg"
    faq = a.get('faq') or []
    if 'wwl_' in PICS.get(a['slug'], '') and 'wwl_editor' not in PICS[a['slug']]:
        body = PICS[a['slug']].split('<b class')[0].replace('<img ', '<img class="fig" fetchpriority="high" ') + body
    m = re.search(r'<div class="m-ans">.*?</div>', body)  # 「この記事のまとめ」を abstract にも使う
    summ = [plain(x) for x in re.findall(r'<li>(.*?)</li>', m.group(0))] if m else []
    own = a['slug'] == 'hajimeru-riyu'
    art = {'@type': 'Article', '@id': url + '#article', 'headline': a['title'], 'description': a['desc'], 'image': og, 'datePublished': pub, 'dateModified': mod,
           'articleSection': cat, 'inLanguage': 'ja', 'mainEntityOfPage': url, 'url': url,
           'author': {'@id': PERSON['@id']} if own else {'@id': TEAM['@id']}, 'editor': {'@id': PERSON['@id']},
           'publisher': {'@id': ORG['@id']}, 'copyrightHolder': {'@id': ORG['@id']}, 'copyrightYear': int(pub[:4]), 'isPartOf': {'@id': SITE['@id']},
           'about': {'@type': 'Thing', 'name': '人的資本経営'}, 'isAccessibleForFree': True}
    if a.get('themes'):
        art['keywords'] = [TN[t] for t in a['themes']]
    if a.get('seo'):
        art['alternativeHeadline'] = a['seo']
    if summ:
        art['abstract'] = '。'.join(s.rstrip('。') for s in summ) + '。'
    cite = sources(body)
    if cite:
        art['citation'] = cite
    graph = [art,
             {'@type': 'BreadcrumbList', 'itemListElement': [{'@type': 'ListItem', 'position': k + 1, 'name': n, 'item': u} for k, (n, u) in enumerate([('リミー', BASE), (NAME, BASE + 'media/'), (a['title'], url)])]}]
    fh = ''
    if faq:
        graph.append({'@type': 'FAQPage', 'mainEntity': [{'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': t}} for q, t in faq]})
        fh = '<div class="m-faq"><h2>よくある質問</h2>' + ''.join(f'<h3>{q}</h3><p>{t}</p>' for q, t in faq) + '</div>'
    k = [c['slug'] for c in COLUMNS].index(a['slug']) if a in COLUMNS else -1
    rel = [COLUMNS[(k + n) % len(COLUMNS)] for n in (1, 2, 3)]
    rh = '<div class="m-rel"><h2>あわせて読む</h2><ul>' + ''.join(f'<li><a href="media/{c["slug"]}/">{c["title"]}</a></li>' for c in rel) + '</ul></div>'
    when = f'公開 <time datetime="{pub}">{a["date"]}</time>' + (f'　更新 <time datetime="{mod}">{a["upd"]}</time>' if a.get('upd') and a['upd'] != a['date'] else '')
    thl = ('<p class="m-th">' + ''.join(f'<a href="media/?theme={t}">{TN[t]}</a>' for t in a.get('themes', [])) + '</p>') if a.get('themes') else ''
    by = '文：<a href="representative">四戸美穂</a>（編集長）' if own else f'文：{NAME} 編集部（株式会社リミー）　編集・確認：<a href="representative">四戸美穂</a>（編集長）'
    out(a['slug'], (a.get('seo') or a['title']) + '｜' + NAME, a['desc'], f'''<div class="m-band"><div class="wrap"><a href="media/">{NAME}<span>{SUB}</span></a>{SF}</div></div><article class="art"><div class="narrow"><p class="src"><a href="media/">記事一覧</a>　/　{cat}　{when}<br>{by}</p><h1>{a['title']}</h1>{thl}{body}{AI_NOTE if 'wwl_' in body.replace('wwl_editor', '') else ''}{fh}{rh}
{SEMI if a in COLUMNS else ''}<div class="m-note"><b>お話を聞かせてくださる会社・専門家の方を探しています。</b><br>公開を記念して、1記事は取材も掲載も無料です。オンラインで30分です。<a href="media/#shuzai">取材について見る</a></div>
<div class="m-pub"><img src="assets/logo_reme.png" alt="リミー（RE:Me）"><div>「{NAME}（{SUB}）」は、<a href="company.html">株式会社リミー</a>が運営するメディアです。リミーは、中小企業が社員一人ひとりとの対話から人的資本経営を進めるための Webツール「<a href="reme/">リミー</a>」を開発・運営しています。</div></div></div></article>''', graph, og, pub, mod, cat)


def pic(k, alt, num=''):
    """記事の中身を絵にした表紙。num＝データ記事の数字（小さな札）"""
    return f'<img src="assets/wwl_{k}.webp" width="1200" height="670" alt="{alt}（AIで作成したイメージ）">' + (f'<b class="num">{num}<i>%</i></b>' if num else '')


PICS = {'rishokuritsu-2025': pic('gyoshu', '高さの違う台に並んだ、さまざまな職業の道具', '13.7'),
        'shinsotsu-3nen': pic('shinsotsu', '並んだ9脚の椅子のうち、3脚だけ色が違う', '31.2'),
        'yameru-riyu': pic('riyu', '財布と男性の靴、時計と女性の靴'),
        'sodan': pic('sodan', '片方が倒れた糸電話', '71.2'),
        'rishokuritsu-keisan': pic('keisan', '人の形の駒から、3つだけ離して並べた様子'),
        'kashika-shishin-2026': pic('shishin', '噛み合う2つの歯車と、その前に立つ人の形の駒'),
        'ikukyu-2025': number_pic('男性の育休取得率', '50.9', [b for _, _, b in IKUKYU], lambda v: v >= 50.9),  # 2026-12-04 Gamma の絵（媒体ライブラリ 0aa6m7gqc7u3qah）を取り込めなかったので、数字の表紙で仮置き
        'nyusha-90nichi': pic('mensetsu', '芽から大きく育っていく3つの鉢'),
        'hajimeru-riyu': '<img src="assets/wwl_editor.webp" alt="編集長 四戸美穂">'}
# 並べ方：1本目を大きく、2〜4本目を右に、5本目から4列（最後の枠は取材の募集）。取材記事は別の段にまとめる
CALL = ('<a class="m-card call" href="media/#shuzai"><div class="pic"><img src="assets/wwl_shuzai.webp" alt=""></div>'
        '<div class="t"><small>取材のご案内</small><h3>お話を聞かせてくださる会社を探しています</h3></div></a>')
# 画面の下の方（5本目から）の絵は遅れて読む
allc = [card(c['slug'], c['cat'], c['date'], c['title'], c['desc'], PICS[c['slug']].replace('<img ', '<img loading="lazy" ') if k >= 4 else PICS[c['slug']], ' lead' if k == 0 else '', c['themes']) for k, c in enumerate(COLUMNS)]
# テーマ・検索の結果に使う控え（全記事を同じ大きさのカードで）。JS が複製して並べる
pool = ''.join(card(c['slug'], c['cat'], c['date'], c['title'], c['desc'], PICS[c['slug']].replace('<img ', '<img loading="lazy" '), '', c['themes']) for c in COLUMNS)
cnt = {k: sum(k in c['themes'] for c in COLUMNS) for k, _ in THEMES}
chips = f'<button type="button" data-t="" aria-pressed="true">すべて<small>{len(COLUMNS)}</small></button>' + ''.join(
    f'<button type="button" data-t="{k}" aria-pressed="false">{n}<small>{cnt[k]}</small></button>' for k, n in THEMES if cnt[k])
find = f'<div class="m-find"><div class="wrap"><div class="m-chips" role="group" aria-label="テーマで絞る">{chips}</div>{SF}</div></div>'
res = (f'<section class="m-sec" id="m-res" hidden><div class="wrap"><div class="m-res-h"><h2 id="m-res-t"></h2><a id="m-res-x">すべての記事に戻る</a></div>'
       f'<div class="m-grid" id="m-res-g"></div><div class="m-none" id="m-res-0" hidden>見つかりませんでした。言葉を短くするか、ほかの言葉でお試しください。</div></div></section><template id="m-pool">{pool}</template>')
FIND_JS = '''<script>
(()=>{const T=%s,pool=document.getElementById('m-pool').content,sec=document.getElementById('m-res'),g=document.getElementById('m-res-g'),h=document.getElementById('m-res-t'),none=document.getElementById('m-res-0'),
main=[...document.querySelectorAll('section.m-sec')].filter(e=>e!==sec),inp=document.querySelector('.m-find input'),bs=[...document.querySelectorAll('.m-chips button')];let idx=null,th='';
const nz=s=>(s||'').normalize('NFKC').toLowerCase();
const load=()=>idx||(idx=fetch('/media/search.json').then(r=>r.json()));
const esc=s=>s.replace(/[&<>"]/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]));
function snip(t,w){const i=nz(t).indexOf(w);if(i<0)return'';const a=Math.max(0,i-30);return(a?'…':'')+esc(t.slice(a,i))+'<mark>'+esc(t.slice(i,i+w.length))+'</mark>'+esc(t.slice(i+w.length,i+w.length+50))+'…'}
async function run(push){const q=inp.value.trim();bs.forEach(b=>b.setAttribute('aria-pressed',b.dataset.t===th));
 const u=new URL(location.href);u.search='';if(th)u.searchParams.set('theme',th);if(q)u.searchParams.set('q',q);history.replaceState(null,'',u.pathname+u.search+u.hash);
 if(!th&&!q){sec.hidden=true;main.forEach(e=>e.hidden=false);return}
 let rows=[...pool.querySelectorAll('.m-card')].map(c=>({c,slug:c.dataset.slug,th:c.dataset.th.split(' ')}));if(th)rows=rows.filter(r=>r.th.includes(th));
 const hits={};if(q){const d=await load(),ws=nz(q).split(/\\s+/).filter(Boolean);rows=rows.filter(r=>{const a=d.find(x=>x.slug===r.slug);if(!a)return false;const all=nz(a.title+' '+a.desc+' '+a.themes+' '+a.cat+' '+a.text);
  if(!ws.every(w=>all.includes(w)))return false;const w=ws[0];hits[r.slug]=nz(a.title+a.desc).includes(w)?'':snip(a.text,w);return true})}
 g.innerHTML='';rows.forEach(r=>{const c=r.c.cloneNode(true);if(hits[r.slug]){const s=document.createElement('span');s.className='hit';s.innerHTML=hits[r.slug];c.querySelector('.t').appendChild(s)}g.appendChild(c)});
 h.textContent=(th?'「'+T[th]+'」の記事':'')+(q?(th?'から':'')+'「'+q+'」の検索結果':'')+'　'+rows.length+'件';none.hidden=rows.length>0;
 sec.hidden=false;main.forEach(e=>e.hidden=true);if(push)sec.scrollIntoView({block:'start'})}
bs.forEach(b=>b.onclick=()=>{th=b.dataset.t;run(true)});
document.querySelector('.m-find form').onsubmit=e=>{e.preventDefault();inp.blur();run(true)};
let tm;inp.addEventListener('input',()=>{clearTimeout(tm);tm=setTimeout(()=>run(false),250)});inp.addEventListener('focus',load,{once:true});
document.getElementById('m-res-x').onclick=()=>{th='';inp.value='';run(false)};
const p=new URLSearchParams(location.search);th=T[p.get('theme')]?p.get('theme'):'';inp.value=p.get('q')||'';if(th||inp.value)run(false)})();
</script>''' % json.dumps(TN, ensure_ascii=False)
top = f'<section class="m-sec"><div class="wrap"><div class="m-top">{allc[0]}<div class="m-side">{"".join(allc[1:4])}</div></div></div></section>'
more = f'<section class="m-sec"><div class="wrap"><h2>最新記事</h2><div class="m-grid">{"".join(allc[4:])}{CALL}</div>{AI_NOTE}</div></section>'
ivs = ''.join(card(i['slug'], i['industry'], i['date'], i['title'], i['company'] + '　' + i['person'],
                   '<img src="' + i['img'] + '" alt="">') for i in INTERVIEWS)
iv_sec = f'<section class="m-sec"><div class="wrap"><h2>取材</h2><div class="m-grid">{ivs}</div></div></section>' if ivs else ''
qs = ''.join(f'<li>{q}</li>' for q in QUESTIONS)
qs_pro = ''.join(f'<li>{q}</li>' for q in QUESTIONS_PRO)

if __name__ == '__main__':
    out('', f'{NAME}（{SUB}）｜中小企業の人的資本経営メディア｜株式会社リミー', f'{NAME}（{SUB}）。{TAG}中小企業の経営者・人事の方と、人的資本経営を支える社会保険労務士などの専門家に、何を変えたら人が続くようになったのかを伺います。株式会社リミー発行。', f'''
<header class="m-hero"><div class="wrap"><div>{OWN}<h1 lang="en">{NAME}</h1><p class="sub">{SUB}</p><p class="tag">{TAG}</p></div><a class="btn btn-primary" href="#shuzai">取材を受ける</a></div></header>
{find}{res}{top}{more}{iv_sec}<div style="height:56px;background:#FAFAF7"></div>
<section class="soft" id="shuzai"><div class="wrap">
<div class="eyebrow">For companies &amp; experts</div><h2>お話を聞かせてくださる会社・専門家の方を探しています</h2>
<p class="lead">中小企業の人的資本経営の実践を、経営者・人事の方と、それを支える社会保険労務士・コンサルタントの方に伺います。大きな制度や、きれいな数字は要りません。公開を記念して、1記事は取材も掲載も無料です。</p>
<p style="font-size:14px;color:var(--muted)">取材は営業とは分けています。取材をきっかけに、リミーのご案内や営業のご連絡をすることはありません。</p>
<ol class="m-steps"><li><b>ご連絡</b>メールで一言ください。日程を決めます。</li><li><b>取材 30分</b>オンラインで四戸がお話を伺います。</li><li><b>原稿の確認</b>公開の前に、原稿を見ていただきます。</li><li><b>公開</b>社名とサイトへのリンクを載せます。</li></ol>
<div class="m-ask"><div><h3>お聞きすること（会社の方）</h3><ol class="m-q">{qs}</ol><h3 style="margin-top:22px">お聞きすること（専門家の方）</h3><ol class="m-q">{qs_pro}</ol></div><img class="fig" src="assets/wwl_shuzai.webp" width="1200" height="670" alt="向かい合った2脚の椅子とマイク（AIで作成したイメージ）" loading="lazy"></div>
<p style="margin-top:24px"><a class="btn btn-primary" href="{MAIL}">取材について連絡する</a></p></div></section>
{FIND_JS}<section style="padding:32px 0"><div class="wrap"><p class="src">「{NAME}（{SUB}）」は、中小企業の人的資本経営を、社員一人ひとりとの対話から進める Webツール「<a href="reme/">リミー</a>」を開発・運営する<a href="company.html">株式会社リミー</a>が運営しています。</p></div></section>''',
        [{'@type': 'CollectionPage', '@id': BASE + 'media/#page', 'name': f'{NAME}（{SUB}）', 'url': BASE + 'media/', 'inLanguage': 'ja', 'publisher': {'@id': ORG['@id']}, 'isPartOf': {'@id': SITE['@id']},
          'mainEntity': {'@type': 'ItemList', 'itemListElement': [{'@type': 'ListItem', 'position': k + 1, 'url': BASE + f"media/{c['slug']}/", 'name': c['title']} for k, c in enumerate(COLUMNS + INTERVIEWS)]}}], BASE + 'assets/wws_og_top.jpg')
    for c in COLUMNS:
        article(c, c['cat'], ART[c['slug']])
    for i in INTERVIEWS:
        article(i, i['industry'], i['body'])
    for p in PREVIEWS:  # 公開前の最終確認（一覧などには入れない）
        g = p['genko']
        article(dict(p, slug=f'genko/{g}/kakunin'), p['industry'], KAKUNIN.format(g=g) + p['body'])
        f = os.path.join(ROOT, 'media', 'genko', g, 'kakunin', 'index.html')
        with open(f, encoding='utf-8') as fh:
            h = fh.read().replace('<head>', '<head>\n<meta name="robots" content="noindex,nofollow,noarchive">', 1)
        with open(f, 'w', encoding='utf-8') as fh:
            fh.write(h)
    # 記事の検索用（2026-12-02）。本文の文字だけ。記事を足せば自動で入る
    def txt(b):
        b = re.sub(r'<(script|style|svg)[\s\S]*?</\1>', ' ', b)
        return re.sub(r'\s+', ' ', re.sub(r'<[^>]+>', ' ', b)).replace('&amp;', '&').strip()
    with open(os.path.join(ROOT, 'media/search.json'), 'w', encoding='utf-8') as f:
        json.dump([{'slug': c['slug'], 'title': c['title'], 'desc': c['desc'], 'cat': c['cat'], 'themes': ' '.join(TN[t] for t in c.get('themes', [])),
                    'text': txt(ART[c['slug']]) + ' ' + ' '.join(q + ' ' + t for q, t in c.get('faq') or [])} for c in COLUMNS], f, ensure_ascii=False, separators=(',', ':'))
    # RSS と sitemap（記事を足せば自動で入る）
    from email.utils import format_datetime
    from datetime import datetime, timezone, timedelta
    from xml.sax.saxutils import escape
    items = ''.join(f"<item><title>{escape(c['title'])}</title><link>{BASE}media/{c['slug']}/</link><guid>{BASE}media/{c['slug']}/</guid><description>{escape(c['desc'])}</description><pubDate>{format_datetime(datetime.strptime(c['date'], '%Y.%m.%d').replace(tzinfo=timezone(timedelta(hours=9))))}</pubDate></item>" for c in COLUMNS + INTERVIEWS)
    with open(os.path.join(ROOT, 'media/feed.xml'), 'w', encoding='utf-8') as f:
        last = format_datetime(datetime.strptime(max(c.get('upd', c['date']) for c in COLUMNS + INTERVIEWS), '%Y.%m.%d').replace(tzinfo=timezone(timedelta(hours=9))))
        f.write(f'<?xml version="1.0" encoding="UTF-8"?><rss version="2.0" xmlns:atom="http://www.w3.org/2005/Atom"><channel><title>{NAME}（{SUB}）｜株式会社リミー</title><link>{BASE}media/</link>'
                f'<atom:link href="{BASE}media/feed.xml" rel="self" type="application/rss+xml"/><description>{TAG}</description><language>ja</language><lastBuildDate>{last}</lastBuildDate>{items}</channel></rss>\n')
    sp = os.path.join(ROOT, 'sitemap.xml')
    sm = re.sub(r'  <url><loc>https://remenow.tokyo/media/.*\n', '', open(sp, encoding='utf-8').read())
    rows = [('media/', max(c.get('upd', c['date']) for c in COLUMNS + INTERVIEWS))] + [(f"media/{c['slug']}/", c.get('upd', c['date'])) for c in COLUMNS + INTERVIEWS]
    sm = sm.replace('</urlset>', ''.join(f"  <url><loc>{BASE}{u}</loc><lastmod>{d.replace('.', '-')}</lastmod><changefreq>weekly</changefreq><priority>0.8</priority></url>\n" for u, d in rows) + '</urlset>')
    open(sp, 'w', encoding='utf-8').write(sm)
    # AI検索向けの案内 /llms.txt（2026-12-01）。会社の公開ページとメディアの記事だけを並べる。
    # 限定公開のページ（business-design・genba・apply・yameru・ai-shain など）は絶対に載せない
    ll = [f'# 株式会社リミー（RE:Me）', '',
          '> 中小企業の人的資本経営を、企業価値に。株式会社リミーは、社員一人ひとりとの対話から人的資本経営を進める Webツール「リミー」を開発・運営し、メディア「WHY WE STAY（いる理由）」を発行しています。東京都豊島区。2026年10月1日設立。', '',
          '## 会社', '',
          f'- [株式会社リミー]({BASE}): 会社の入口', f'- [会社概要]({BASE}company): 所在地・設立・事業', f'- [代表 四戸美穂]({BASE}representative): 代表取締役・{NAME} 編集長',
          f'- [リミー]({BASE}reme/): 中小企業向け。社員の状態を90日ごとに測り、対話から人的資本経営を進める Webツール', f'- [メイ]({BASE}mei/): ESG経営支援ツール', '',
          f'## {NAME}（{SUB}）', '', f'{TAG}発行：株式会社リミー。編集長：四戸美穂。数字は厚生労働省などの一次資料に基づき、各記事に出典を載せています。', '',
          f'- [記事一覧]({BASE}media/)', f'- [RSS]({BASE}media/feed.xml)']
    for c in COLUMNS + INTERVIEWS:
        ll.append(f"- [{c['title']}]({BASE}media/{c['slug']}/): {c['desc']}")
    ll += ['', '## 引用について', '', f'記事の数字を引用するときは、記事の URL と、記事に書いた国の一次資料（出典）をあわせて示してください。']
    open(os.path.join(ROOT, 'llms.txt'), 'w', encoding='utf-8').write('\n'.join(ll) + '\n')
