"""WhatsApp-stil kreativa: razgovor dvojice prijatelja (ilustracija). 1080x1350 i 1080x1920, headless Chrome."""
import os, subprocess

D = os.path.dirname(os.path.abspath(__file__))
CHROME = '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome'

CSS = """
*{box-sizing:border-box;margin:0;padding:0}
html,body{width:1080px;height:%(h)dpx;overflow:hidden}
body{font-family:'Inter',Helvetica,Arial,sans-serif;background:#0b141a;color:#e9edef;position:relative}
.top{margin-top:%(mt)dpx;height:130px;background:#1f2c34;display:flex;align-items:center;gap:26px;padding:0 40px;border-bottom:1px solid #2a3942}
.back{font-size:56px;color:#aebac1;margin-right:-6px}
.av{width:84px;height:84px;border-radius:50%%;background:#6b7c85;display:grid;place-items:center;font-size:44px;font-weight:700;color:#fff}
.nm{font-size:42px;font-weight:600}.st{font-size:28px;color:#8696a0;margin-top:4px}
.chat{position:absolute;top:%(top)dpx;left:0;right:0;bottom:0;padding:22px 34px 0;display:flex;flex-direction:column;gap:11px;
 background:#0b141a radial-gradient(circle at 20%% 30%%,rgba(255,255,255,.025) 0 2px,transparent 3px) 0 0/46px 46px}
.day{align-self:center;background:#182229;color:#8696a0;font-size:26px;padding:8px 22px;border-radius:12px;margin-bottom:6px}
.m{max-width:80%%;font-size:%(fs)dpx;line-height:1.28;padding:12px 22px 30px;border-radius:18px;position:relative}
.m .t{position:absolute;right:18px;bottom:8px;font-size:22px;color:rgba(233,237,239,.6)}
.in{align-self:flex-start;background:#202c33;border-top-left-radius:4px}
.out{align-self:flex-end;background:#005c4b;border-top-right-radius:4px}
.out .t:after{content:' ✓✓';color:#53bdeb}
.gap{height:10px}
.img{padding:8px 8px 34px;width:560px}
.shot{border-radius:12px;overflow:hidden;background:#111214;font-family:'Inter',sans-serif}
.sh-h{background:#18191b;padding:18px 20px;display:flex;align-items:center;justify-content:space-between}
.sh-b{font-weight:800;letter-spacing:.12em;font-size:22px}.sh-b span{color:#f2b632}
.sh-w{font-size:20px;color:#9a978f}
.sh-c{padding:12px 20px 14px;display:grid;gap:6px}
.sh-l{font-size:20px;color:#f2b632;font-weight:700;letter-spacing:.06em;text-transform:uppercase}
.ex{display:flex;justify-content:space-between;font-size:23px;padding:7px 0;border-bottom:1px solid #26272a}
.ex b{color:#fff;font-weight:600}.ex i{font-style:normal;color:#9a978f}
.ok{color:#3ecf8e}
.coach{display:flex;gap:14px;align-items:flex-start;background:#1d1b14;border:1px solid #3a3424;border-radius:10px;padding:12px 14px;margin-top:4px}
.coach img{width:48px;height:48px;border-radius:50%%;object-fit:cover;object-position:50%% 8%%;background:#2a2a2a}
.coach p{font-size:21px;line-height:1.3;color:#e9e6dc}.coach p b{color:#f2b632}
.lbl{position:absolute;left:0;right:0;bottom:%(lb)dpx;padding:22px 40px;background:linear-gradient(transparent,#0b141a 40%%);display:flex;justify-content:space-between;align-items:flex-end;font-size:24px;color:#8696a0}
.lbl b{color:#e9edef;font-size:28px}
"""

SHOT = """<div class="shot">
 <div class="sh-h"><div class="sh-b">URSA <span>PROTOCOL</span></div><div class="sh-w">Tjedan 3 · Dan 2</div></div>
 <div class="sh-c">
  <div class="sh-l">Trening danas</div>
  <div class="ex"><b>Potisak s klupe</b><i>4 × 8 <span class="ok">✓</span></i></div>
  <div class="ex"><b>Veslanje šipkom</b><i>4 × 10 <span class="ok">✓</span></i></div>
  <div class="ex"><b>Potisak iznad glave</b><i>3 × 10</i></div>
  <div class="sh-l" style="margin-top:6px">Prehrana danas</div>
  <div class="ex"><b>2.350 kcal</b><i>180 g proteina</i></div>
  <div class="coach"><img src="ursa-hero.png"><p><b>Ursa:</b> Dobar tjedan. Od ponedjeljka dižemo kilažu na potisku.</p></div>
 </div></div>"""

MSGS = [
    ('in', 'Brate, opet si krenuo u teretanu? 😄', '19:02'),
    ('in', 'Što radiš drugačije ovaj put?', '19:02'),
    ('gap',),
    ('out', 'Upisao sam se kod Urse 💪', '19:04'),
    ('out', 'Složio mi je plan treninga i prehrane baš za moje tijelo. Evo današnji:', '19:04'),
    ('img', SHOT, '19:05'),
    ('out', 'Svaki tjedan mu pošaljem napredak i on mi prilagodi plan. Prvi put netko stvarno gleda što radim.', '19:05'),
    ('gap',),
    ('in', 'Ja uvijek krenem pa odustanem nakon 2 tjedna 😩', '19:07'),
    ('out', 'Isto sam i ja bio. Riješi njegov kviz, traje 2 min i odmah ti pokaže odakle da kreneš 👇', '19:08'),
    ('out', 'ursaprotocol.com', '19:08'),
    ('in', 'Ok, rješavam sad', '19:09'),
]

SHORT = [
    ('in', 'Brate, što radiš drugačije ovaj put? 😄', '19:02'),
    ('out', 'Upisao sam se kod Urse 💪 Složio mi je plan baš za moje tijelo:', '19:04'),
    ('img', SHOT.replace('<div class="ex"><b>Potisak iznad glave</b><i>3 × 10</i></div>', ''), '19:04'),
    ('out', 'Svaki tjedan pregleda napredak i prilagodi plan.', '19:05'),
    ('in', 'Ja uvijek odustanem nakon 2 tjedna 😩', '19:07'),
    ('out', 'Riješi njegov kviz, 2 min je 👉 <u style="color:#53bdeb">ursaprotocol.com</u>', '19:08'),
]

def html(h):
    tall = h > 1500
    # 9:16: gornjih ~220 px i donjih ~340 px pokriva sučelje Storyja/Reelsa
    cfg = {'h': h, 'fs': 38 if tall else 32, 'mt': 220 if tall else 0, 'top': 350 if tall else 130, 'lb': 330 if tall else 0}
    parts = []
    for m in SHORT:
        if m[0] == 'gap':
            parts.append('<div class="gap"></div>')
        elif m[0] == 'img':
            parts.append(f'<div class="m out img">{m[1]}<span class="t">{m[2]}</span></div>')
        else:
            link = ' style="color:#53bdeb;text-decoration:underline"' if m[1] == 'ursaprotocol.com' else ''
            parts.append(f'<div class="m {m[0]}"><span{link}>{m[1]}</span><span class="t">{m[2]}</span></div>')
    return f"""<!doctype html><html><head><meta charset="utf-8">
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=block" rel="stylesheet">
<style>{CSS % cfg}</style></head><body>
<div class="top"><span class="back">‹</span><div class="av">M</div><div><div class="nm">Marko</div><div class="st">na mreži</div></div></div>
<div class="chat"><div class="day">Danas</div>{''.join(parts)}</div>
<div class="lbl"><span>Ilustracija razgovora</span><b>ursaprotocol.com</b></div>
</body></html>"""

os.makedirs(os.path.join(D, 'out'), exist_ok=True)
for name, h in [('CHAT_PREPORUKA_4x5', 1350), ('CHAT_PREPORUKA_9x16', 1920)]:
    p = os.path.join(D, name + '.html')
    open(p, 'w', encoding='utf-8').write(html(h))
    out = os.path.join(D, 'out', name + '.png')
    subprocess.run([CHROME, '--headless=new', '--disable-gpu', '--hide-scrollbars', '--virtual-time-budget=6000',
                    '--force-device-scale-factor=1', f'--window-size=1080,{h}', f'--screenshot={out}', 'file://' + p],
                   check=True, capture_output=True)
    print('ok', out)
