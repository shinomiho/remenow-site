"""WHY WE STAY のイラスト（2026-11-24・Gemini）。指示文の控えを兼ねる。作家名・既存作品は指定しない。
使い方：GEMINI_API_KEY=… python3 _build/media_img_gen.py   すでにある絵は作り直さない。"""
import os, sys
D = os.path.expanduser('~/remenow-docs/limee-ai-diagnosis/setsumeikai-peatix')
sys.path.insert(0, D)
os.environ.setdefault('IMAGE_MODEL', 'gemini-3.1-flash-image')
import gen_images as g
OUT = os.path.expanduser('~/remenow-docs/media/why-we-stay')
STYLE = ('Editorial magazine illustration, hand-cut paper collage feel with soft visible paper grain, warm and calm, original composition. '
         'Limited palette: deep forest green #1F4D3F, warm cream #F6F1E6, sand #EADFC9, brick #9C4524, mustard #E3BE72, dark green-black #23302B. '
         'Full-bleed scene filling the whole canvas edge to edge, no frame, no border. Believable modern Japanese small-company workplaces. '
         'Japanese adults of mixed ages and genders, plain everyday work clothes, natural proportions, gentle expressions, simple faces. '
         'Absolutely no text, no letters, no numbers, no logos, no signage, no watermarks. Scene: ')
ITEMS = [
 ('wws_hero', '4:3', 'two people seated across a wooden table by a large window in a small factory office, one a woman in her 50s listening and taking notes, '
  'the other a man in work jacket speaking; a small voice recorder and two tea cups on the table; green plants; behind the glass a workshop.'),
 ('wws_gyoshu', '16:9', 'a wide panorama of five different workplaces side by side like one continuous street cut open: a restaurant kitchen, a care home, '
  'a small shop, a factory, and an office, each with one or two people working.'),
 ('wws_keiei', '16:9', 'a man in his 60s, owner of a small company, standing on an inner mezzanine looking down quietly at his employees working together on the floor below, seen from behind and slightly to the side.'),
 ('wws_asa', '16:9', 'early morning at a small office entrance, colleagues greeting one another with small waves, one just arriving with a bag, another watering a plant, warm low sunlight through the window.'),
 ('wws_watasu', '16:9', 'an experienced woman in her 40s in a workshop showing a younger new colleague how to do a task at a workbench, hands and tools in the centre, the younger one trying it.'),
 ('wws_online', '16:9', 'a woman in her 50s at a home office desk talking with one smiling man on a laptop video call, notebook and pen in hand, a cup of tea, a plant, seen from over her shoulder at an angle.'),
]
if __name__ == '__main__':
    os.makedirs(OUT, exist_ok=True)
    jobs = [g.Job(key=n, out=os.path.join(OUT, n + '.png'), payload=(r, STYLE + p)) for n, r, p in ITEMS]
    print(g.report(g.dispatch(jobs, g.worker, dry_run='--dry' in sys.argv)))
