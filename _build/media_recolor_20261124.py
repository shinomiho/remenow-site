import os,subprocess,numpy as np
from PIL import Image
W='/Users/mihomatuo/remenow-site-media/';S=os.path.dirname(os.path.abspath(__file__))+'/'
# 1) イラストの緑（色相 95〜180度）を青緑（195度前後）へ
for n in ['hero','asa','watasu','keiei','online']:
    im=Image.open(os.path.expanduser(f'~/remenow-docs/media/why-we-stay/wws_{n}.png')).convert('RGB').convert('HSV')
    a=np.array(im).astype(int); h=a[...,0]*360/255
    k=np.clip((h-80)/20,0,1)*np.clip((200-h)/15,0,1)
    h=h+k*(198-h); a[...,0]=(h*255/360).round()
    a[...,1]=(a[...,1]*(1-.2*k)).round(); a[...,2]=np.clip(a[...,2]*(1+.1*k),0,255).round()
    Image.fromarray(a.astype('uint8'),'HSV').convert('RGB').save(S+f'r_{n}.png')
    subprocess.check_call(['cwebp','-quiet','-metadata','none','-q','82','-resize','1200','0',S+f'r_{n}.png','-o',W+f'assets/wws_{n}.webp'])
# 2) ページの色
p=W+'_build/build_media.py';s=open(p).read()
for a,b in [('#1F4D3F','#@M'),('#9C4524','#@S'),('#@M','#7A2E22'),('#@S','#2F5D62'),('#F6F1E6','#FBF6F0'),('#EADFC9','#F3E1D3'),('#D5C8AE','#DDC6B4'),('#23302B','#33211C'),('#59625B','#6E5A52'),
            ('rgba(35,48,43,.14)','rgba(51,33,28,.14)'),('#E08A5F','#F2C879'),('#5E8C7A','#B5715F')]:
    s=s.replace(a,b)
# グラフは「高い＝れんが、低い＝青緑」
a="c = '#2F5D62' if v > 13.7 else '#7A2E22'"; assert s.count(a)==1; s=s.replace(a,"c = '#A8432B' if v > 13.7 else '#2F5D62'")
a='全体より高い業種をれんが色、低い業種を緑'; assert s.count(a)==1; s=s.replace(a,'全体より高い業種をれんが色、低い業種を青緑')
open(p,'w').write(s)
# 3) 編集長の絵
for q in [S+'ed.html',W+'_build/wws_editor_pic.html']:
    t=open(q).read().replace('#9C4524','#2F5D62'); open(q,'w').write(t)
C='/Applications/Google Chrome.app/Contents/MacOS/Google Chrome'
subprocess.call([C,'--headless','--disable-gpu','--hide-scrollbars','--window-size=1200,675','--virtual-time-budget=6000','--screenshot='+S+'ed_out.png','file://'+S+'ed.html'],stderr=subprocess.DEVNULL)
subprocess.check_call(['cwebp','-quiet','-metadata','none','-q','86',S+'ed_out.png','-o',W+'assets/wws_editor.webp'])
subprocess.check_call(['python3','_build/build_media.py'],cwd=W)
for n,u,h in [('b_top','',1700),('b_data','rishokuritsu-2025/',2500),('b_hen','hajimeru-riyu/',2700)]:
    subprocess.call([C,'--headless','--disable-gpu','--hide-scrollbars',f'--window-size=1200,{h}','--virtual-time-budget=8000',f'--screenshot={S}{n}.png','http://localhost:8783/media/'+u],stderr=subprocess.DEVNULL)
