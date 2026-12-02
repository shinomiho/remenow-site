# 止まらない投稿 LP の見本用の写真を Gemini で作る（人は入れない・お客さまが送りそうな写真）
# 二重課金を防ぐ：出力があるものは作らない。失敗・タイムアウトでも送り直さない。
import base64, json, os, subprocess, sys, urllib.request
OUT = os.path.join(os.path.dirname(__file__), 'photos')
os.makedirs(OUT, exist_ok=True)
KEY = subprocess.check_output(['security', 'find-generic-password', '-a', os.environ['USER'], '-s', 'gemini-api-key', '-w']).decode().strip()
MODEL = 'gemini-3.1-flash-image-preview'
COMMON = ('Photorealistic lifestyle photo shot on a smartphone by a small business owner for Instagram, '
          'bright soft natural window light, airy and warm, shallow depth of field, clean modern Japanese aesthetic, '
          'muted natural colors (cream, sage, terracotta, light wood), no people, no faces, no hands, no text, no logos, no watermark. '
          'Square composition, subject centered.')
JOBS = {
    'p1_mugs': 'Handmade ceramic mugs in soft glaze colors displayed on a linen-covered table at a small outdoor craft market, morning light, a few dried flowers in a small vase.',
    'p2_desk': 'A tidy workshop table prepared for a small home class: open notebook with handwritten notes, a cup of coffee, a small potted plant, a laptop edge, warm morning sunlight across light oak wood.',
    'p3_sweets': 'Homemade baked goods (scones and small cakes) arranged on a light wood board beside a ceramic teapot near a bright window, inviting and simple.',
}
for name, prompt in JOBS.items():
    path = os.path.join(OUT, name + '.png')
    if os.path.exists(path):
        print('skip', name); continue
    body = json.dumps({'contents': [{'parts': [{'text': prompt + ' ' + COMMON}]}],
                       'generationConfig': {'responseModalities': ['IMAGE'], 'imageConfig': {'aspectRatio': '1:1'}}}).encode()
    req = urllib.request.Request(f'https://generativelanguage.googleapis.com/v1beta/models/{MODEL}:generateContent',
                                 data=body, headers={'x-goog-api-key': KEY, 'Content-Type': 'application/json'})
    try:
        import ssl, certifi; r = json.load(urllib.request.urlopen(req, timeout=180, context=ssl.create_default_context(cafile=certifi.where())))
    except Exception as e:
        print('FAILED (not retrying)', name, e); continue
    parts = r.get('candidates', [{}])[0].get('content', {}).get('parts', [])
    img = next((p['inlineData']['data'] for p in parts if 'inlineData' in p), None)
    if not img:
        print('NO IMAGE', name, json.dumps(r)[:300]); continue
    open(path, 'wb').write(base64.b64decode(img)); print('ok', name)
