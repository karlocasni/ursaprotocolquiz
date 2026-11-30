"""Gradi 10 statika (1080x1350) kao HTML i renderira ih headless Chromeom u out/*.png."""
import os, subprocess, sys

D = os.path.dirname(os.path.abspath(__file__))
CHROME = '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome'

BASE = """<!doctype html><html><head><meta charset="utf-8">
<link href="https://fonts.googleapis.com/css2?family=Archivo:wdth,wght@62..125,500..900&family=Inter:wght@400;500;600;700;800&display=block" rel="stylesheet">
<style>
*{box-sizing:border-box;margin:0;padding:0}
html,body{width:1080px;height:1350px;overflow:hidden}
body{font-family:Inter,Arial,sans-serif;color:#fff;background:#0e0f10;position:relative}
.d{font-family:Archivo,Arial Narrow,sans-serif;font-stretch:72%;font-weight:900;text-transform:uppercase;line-height:.9;letter-spacing:-.01em}
.y{color:#f2b632}
.glow{position:absolute;inset:0;background:radial-gradient(ellipse 70% 55% at 70% 62%,rgba(242,182,50,.20),transparent 70%)}
.grain{position:absolute;inset:0;opacity:.07;background-image:repeating-linear-gradient(0deg,#fff 0 1px,transparent 1px 3px)}
.sig{font-family:Archivo,sans-serif;font-stretch:100%;font-weight:700;letter-spacing:.14em;text-transform:uppercase;font-size:24px}
.url{font-weight:700;font-size:30px;letter-spacing:.01em}
.cutout{position:absolute;bottom:0;filter:drop-shadow(0 30px 60px rgba(0,0,0,.55))}
</style></head><body>%s</body></html>"""

def foot(left='STJEPAN URSA, TRENER', dark=False):
    c = '#141414' if dark else '#fff'
    bg = '#f4f2ec' if dark else '#0e0f10'
    return f'<div style="position:absolute;left:64px;right:64px;bottom:52px;display:flex;justify-content:space-between;align-items:flex-end;color:{c}"><span class="sig" style="background:{bg};padding:8px 14px;border-radius:8px;margin:-8px -14px">{left}</span><span class="url" style="background:{bg};padding:8px 16px;border-radius:8px;margin:-8px -16px">ursaprotocol.com</span></div>'

C = {}

# 1 Founder message
C['URSA_OVONIJEKVIZ'] = f'''<div class="glow"></div>
<img class="cutout" src="ursa-hero.png" style="right:-120px;height:1060px">
<div style="position:absolute;left:64px;top:84px;width:640px">
<div class="sig y" style="margin-bottom:26px">Poruka od Urse</div>
<div class="d" style="font-size:118px">Ovo nije<br>kviz za<br>zabavu.</div>
<div style="font-size:40px;font-weight:600;line-height:1.25;margin-top:34px;max-width:560px">Ovo je 90 dana rada sa mnom. Plan treninga i prehrane za tvoje tijelo i netko tko te prati.</div>
</div>
<div style="position:absolute;left:0;right:0;bottom:0;height:150px;background:linear-gradient(transparent,rgba(14,15,16,.95))"></div>{foot()}'''

# 2 Signs checklist (yellow)
items = ['Treniraš, a tijelo se ne mijenja', 'Odustaneš nakon par tjedana', 'Ne znaš što i koliko jesti', 'Želiš plan, a ne još jedan savjet']
C['CHECK_OVOJEZATEBE'] = f'''<div style="position:absolute;inset:0;background:#f2b632"></div>
<img class="cutout" src="ursa-flex.png" style="right:-150px;height:820px;filter:drop-shadow(0 20px 40px rgba(0,0,0,.35))">
<div style="position:absolute;left:64px;top:80px;right:64px;color:#141414">
<div class="d" style="font-size:132px">Ovo je<br>za tebe ako:</div>
<div style="margin-top:46px;display:grid;gap:26px;max-width:600px">{''.join(f'<div style="display:flex;gap:22px;align-items:center;font-size:40px;font-weight:700;line-height:1.15"><span style="flex:none;width:52px;height:52px;border:5px solid #141414;border-radius:6px;display:grid;place-items:center;font-size:36px">✓</span><span>{t}</span></div>' for t in items)}</div>
</div>{foot(dark=True)}'''

# 3 Callout men 30+
C['CALLOUT_MUSKARCI30'] = f'''<div class="glow" style="background:radial-gradient(ellipse 60% 50% at 30% 70%,rgba(242,182,50,.18),transparent 70%)"></div>
<img class="cutout" src="ursa-hero.png" style="left:-170px;height:1000px">
<div style="position:absolute;right:64px;top:90px;width:560px;text-align:right">
<div class="d y" style="font-size:132px">Muškarci<br>30+</div>
<div class="d" style="font-size:86px;margin-top:40px;line-height:.95">Više treninga<br>nije rješenje.</div>
<div class="d y" style="font-size:86px;margin-top:18px;line-height:.95">Pravi plan<br>jest.</div>
<div style="font-size:34px;font-weight:600;line-height:1.3;margin-top:36px">90 dana. Trening i prehrana napravljeni za tvoje tijelo.</div>
</div>{foot()}'''

# 4 Quote from quiz answers
C['CITAT_TIJELOSENEMIJENJA'] = f'''<img class="cutout" src="ursa-hero.png" style="right:-60px;height:640px;opacity:.95">
<div style="position:absolute;left:64px;top:90px;right:64px">
<div class="d y" style="font-size:240px;line-height:.6">“</div>
<div style="font-size:66px;font-weight:800;line-height:1.12;margin-top:10px;max-width:900px">Treniram već duže vrijeme, ali moje tijelo se ne mijenja.</div>
<div style="font-size:32px;color:#b9b6ae;margin-top:34px;max-width:560px;line-height:1.35">Najčešći odgovor u mom kvizu. Ako je i tvoj, problem nije u trudu nego u planu.</div>
</div>{foot()}'''

# 5 Guarantee with Ursa
C['GARANCIJA_URSA'] = f'''<div class="glow"></div>
<img class="cutout" src="ursa-flex.png" style="right:-110px;height:900px">
<div style="position:absolute;left:64px;top:86px;width:620px">
<div class="d" style="font-size:170px">90 dana</div>
<div class="d y" style="font-size:118px;margin-top:6px">ili ti<br>vraćam<br>sve.</div>
<div style="font-size:36px;font-weight:600;line-height:1.3;margin-top:38px;max-width:520px">Prati plan. Ako ne vidiš promjenu, vraćam ti cijeli iznos i još 200 €.</div>
</div>{foot()}'''

# 6 Us vs Them
rows = [('Plan s interneta', 'Plan za tvoje tijelo'), ('Nitko ne gleda napredak', 'Ursa pregleda napredak'), ('Plan se ne mijenja', 'Prilagodba svaki tjedan'), ('Sam si kad zapneš', 'Podrška kad god pitaš')]
C['USPOREDBA_SAMVSURSA'] = f'''<div style="position:absolute;left:64px;top:80px;right:64px">
<div class="d" style="font-size:104px">Sam <span class="y">ili</span><br>uz trenera</div>
<div style="display:grid;grid-template-columns:1fr 1fr;gap:0;margin-top:50px;border-radius:14px;overflow:hidden;font-size:34px;font-weight:700;line-height:1.2">
<div style="background:#1f2023;padding:22px 26px;color:#8d8a84;font-size:24px;letter-spacing:.12em" class="sig">Sam</div><div style="background:#f2b632;color:#141414;padding:22px 26px;font-size:24px;letter-spacing:.12em" class="sig">Ursa Protocol</div>
{''.join(f'<div style="background:#18191b;padding:28px 26px;color:#8d8a84;border-top:1px solid #2a2b2e">✕ {a}</div><div style="background:#24211a;padding:28px 26px;border-top:1px solid #3a3424">✓ {b}</div>' for a,b in rows)}
</div></div>
<img class="cutout" src="ursa-hero.png" style="right:-40px;height:430px;opacity:.9">{foot()}'''

# 7 Social proof number (from VSL copy)
C['BROJKA_1012'] = f'''<div class="glow" style="background:radial-gradient(ellipse 60% 45% at 50% 45%,rgba(242,182,50,.22),transparent 70%)"></div>
<div style="position:absolute;left:64px;right:64px;top:110px;text-align:center">
<div class="sig" style="color:#b9b6ae">Petar, Matej, Josip i još</div>
<div class="d y" style="font-size:330px;line-height:.85;margin-top:18px">1.012</div>
<div class="d" style="font-size:78px;margin-top:22px">muškaraca je krenulo<br>iz iste točke kao ti.</div>
</div>
<img class="cutout" src="ursa-flex.png" style="left:50%;transform:translateX(-50%);height:520px">{foot()}'''

# 8 FAQ objection: no time
C['FAQ_NEMAMVREMENA'] = f'''<div style="position:absolute;inset:0;background:#f4f2ec"></div>
<div style="position:absolute;left:64px;right:64px;top:84px;color:#141414">
<div style="display:inline-block;background:#141414;color:#fff;border-radius:40px;padding:22px 34px;font-size:44px;font-weight:700">„Nemam vremena.”</div>
<div class="d" style="font-size:112px;margin-top:56px">Treba ti<br>manje nego<br>misliš.</div>
<div style="display:grid;gap:18px;margin-top:44px;font-size:38px;font-weight:600;max-width:560px">
<div><b style="color:#b07d0a">45–60 min</b> trening</div><div><b style="color:#b07d0a">3–5 puta</b> tjedno</div><div><b style="color:#b07d0a">15–20 min</b> priprema obroka</div></div>
</div>
<img class="cutout" src="ursa-hero.png" style="right:-140px;height:860px;filter:drop-shadow(0 20px 40px rgba(0,0,0,.25))">{foot(dark=True)}'''

# 9 Contrarian: not lazy, no plan
C['NISILIJEN_NEMASPLAN'] = f'''<div class="glow"></div>
<img class="cutout" src="ursa-flex.png" style="left:-120px;height:900px;opacity:.95">
<div style="position:absolute;right:64px;top:110px;width:560px;text-align:right">
<div class="d" style="font-size:150px">Nisi<br>lijen.</div>
<div class="d y" style="font-size:150px;margin-top:20px">Nemaš<br>plan.</div>
<div style="font-size:34px;font-weight:600;line-height:1.3;margin-top:40px">Svaki trening i obrok isplaniran za tvoje tijelo. Ti samo pratiš.</div>
</div>{foot()}'''

# 10 Personal coaching: Ursa reviews your progress
C['URSA_PREGLEDAVA'] = f'''<div style="position:absolute;inset:0;background:linear-gradient(160deg,#16171a,#0e0f10 60%)"></div>
<img class="cutout" src="ursa-hero.png" style="right:-90px;height:980px">
<div style="position:absolute;left:64px;top:92px;width:600px">
<div class="sig y">Nije aplikacija. Nije PDF.</div>
<div class="d" style="font-size:120px;margin-top:26px">Ja osobno<br>gledam tvoj<br>napredak.</div>
<div style="font-size:36px;font-weight:600;line-height:1.3;margin-top:36px;max-width:520px">Svaki tjedan pregled i prilagodba plana. 90 dana, bez odustajanja.</div>
</div>
<div style="position:absolute;left:0;right:0;bottom:0;height:150px;background:linear-gradient(transparent,rgba(14,15,16,.95))"></div>{foot()}'''

only = sys.argv[1:] or list(C)
for name in only:
    html = os.path.join(D, name + '.html')
    open(html, 'w', encoding='utf-8').write(BASE.replace('%s', C[name]))
    out = os.path.join(D, 'out', name + '_4x5.png')
    subprocess.run([CHROME, '--headless=new', '--disable-gpu', '--hide-scrollbars', '--virtual-time-budget=6000',
                    '--force-device-scale-factor=1', '--window-size=1080,1350', f'--screenshot={out}', 'file://' + html],
                   check=True, capture_output=True)
    print('ok', name)
