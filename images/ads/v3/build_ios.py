"""Kreative koje izgledaju kao iPhone WhatsApp (tamna tema), razgovor s Ursom. 1080x1350.
Ursa piše gledatelju ("Ti"), sve tvrdnje su stvarne (plan, tjedni pregled, rate, garancija, 45-60 min).
python3 build_ios.py [IME ...]"""
import os, sys, subprocess

D = os.path.dirname(os.path.abspath(__file__))
CHROME = '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome'

DOODLE = ("<svg xmlns='http://www.w3.org/2000/svg' width='180' height='180' viewBox='0 0 180 180' fill='none' stroke='%23ffffff' stroke-opacity='.07' stroke-width='2.2' stroke-linejoin='round'>"
          "<rect x='14' y='16' width='34' height='24' rx='5'/><path d='M22 28h18'/><circle cx='92' cy='26' r='13'/><path d='M86 26l4 4 8-8'/>"
          "<path d='M140 14l6 12 13 2-9 9 2 13-12-6-12 6 2-13-9-9 13-2z'/><path d='M20 86c10-16 26-16 36 0'/><rect x='80' y='74' width='28' height='34' rx='4'/><path d='M86 84h16M86 92h16M86 100h10'/>"
          "<path d='M136 80h30v22h-30zM142 80v-6h18v6'/><circle cx='30' cy='148' r='12'/><path d='M30 140v8l6 4'/><path d='M78 140l14 26 14-26z'/><path d='M132 150q14-22 28 0t-28 0'/></svg>")

CSS = """
*{box-sizing:border-box;margin:0;padding:0}
html,body{width:1080px;height:1350px;overflow:hidden}
body{font-family:-apple-system,'SF Pro Text','Inter',Helvetica,Arial,sans-serif;background:#0b0b0b;color:#fff;position:relative}
.sb{height:96px;display:flex;justify-content:space-between;align-items:center;padding:12px 70px 0 92px;font-weight:600;font-size:38px}
.isl{position:absolute;left:50%;top:22px;transform:translateX(-50%);width:300px;height:76px;background:#000;border-radius:40px}
.sbr{display:flex;align-items:center;gap:14px;font-size:30px}
.sig{display:flex;align-items:flex-end;gap:4px;height:26px}.sig i{width:7px;background:#fff;border-radius:2px}
.bat{width:58px;height:28px;border:2.5px solid rgba(255,255,255,.55);border-radius:9px;padding:3px;position:relative}
.bat i{display:block;height:100%;width:70%;background:#fff;border-radius:4px}
.hd{height:126px;display:flex;align-items:center;gap:20px;padding:0 30px;background:#0b0b0b}
.back{display:flex;align-items:center;gap:6px;font-size:44px;font-weight:500}
.av{width:96px;height:96px;border-radius:50%;overflow:hidden;flex:none;background:#333}
.pp{background:url(ursa-wa-avatar.png) center/cover no-repeat;border-radius:50%}
.def{background:#6b7177 url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 96 96'%3E%3Ccircle cx='48' cy='38' r='17' fill='%23cfd3d6'/%3E%3Cpath d='M14 92c4-22 18-32 34-32s30 10 34 32z' fill='%23cfd3d6'/%3E%3C/svg%3E") center/cover no-repeat}
.nm{font-size:40px;font-weight:700}.st{font-size:29px;color:#a7a7a7;margin-top:2px}
.sp{flex:1}
.chat{position:absolute;top:222px;bottom:128px;left:0;right:0;padding:22px 30px 10px;display:flex;flex-direction:column;justify-content:flex-end;gap:12px;
 background:#0b0b0b url("data:image/svg+xml,DOODLE") 0 0/180px 180px;overflow:hidden}
.day{align-self:center;background:#1d1f1f;color:#fff;font-weight:700;font-size:28px;padding:8px 26px;border-radius:14px;margin:4px 0 8px}
.m{max-width:82%;font-size:36px;line-height:1.28;padding:16px 26px 16px;border-radius:30px;position:relative;display:flex;flex-wrap:wrap;align-items:flex-end;gap:0 18px}
.m .t{margin-left:auto;font-size:27px;color:rgba(255,255,255,.6);white-space:nowrap;transform:translateY(4px)}
.in{align-self:flex-start;background:#262628}
.out{align-self:flex-end;background:#134d37}
.out .t:after{content:'';display:inline-block;width:34px;height:18px;margin-left:8px;
 background:url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 34 18'%3E%3Cpath d='M1 10l5 5L17 3M12 13l2 2L26 3' fill='none' stroke='%2353bdeb' stroke-width='2.6' stroke-linecap='round' stroke-linejoin='round'/%3E%3C/svg%3E") no-repeat center/contain}
.in.tail{border-bottom-left-radius:8px}.out.tail{border-bottom-right-radius:8px}
.lnk{color:#53bdeb;text-decoration:underline}
.voice{display:flex;align-items:center;gap:18px;width:640px;padding:16px 22px 14px}
.voice .vav{width:84px;height:84px;border-radius:50%;overflow:hidden;flex:none;position:relative}

.voice .play{width:0;height:0;border-left:30px solid #d0d0d0;border-top:19px solid transparent;border-bottom:19px solid transparent;flex:none}
.wave{display:flex;align-items:center;gap:5px;height:50px;flex:1}.wave i{width:5px;border-radius:3px;background:#8a8a8a}
.wave i.on{background:#53bdeb}
.vmeta{display:flex;justify-content:space-between;font-size:27px;color:rgba(255,255,255,.6);margin-top:4px}
.img{padding:10px 10px 14px;width:610px;display:block}
.img .t{display:block;text-align:right;margin-top:8px}
.shot{border-radius:20px;overflow:hidden;background:#111214}
.sh-h{background:#1a1b1d;padding:18px 22px;display:flex;align-items:center;justify-content:space-between}
.sh-b{font-weight:800;letter-spacing:.12em;font-size:24px}.sh-b span{color:#f2b632}
.sh-w{font-size:22px;color:#9a978f}
.sh-c{padding:10px 22px 16px;display:grid;gap:4px}
.sh-l{font-size:21px;color:#f2b632;font-weight:700;letter-spacing:.06em;text-transform:uppercase;margin-top:6px}
.ex{display:flex;justify-content:space-between;font-size:26px;padding:8px 0;border-bottom:1px solid #26272a}
.ex b{font-weight:600}.ex i{font-style:normal;color:#9a978f}.ok{color:#3ecf8e}
.ip{position:absolute;bottom:0;left:0;right:0;height:128px;background:#0b0b0b;display:flex;align-items:center;gap:24px;padding:0 30px 14px}
.plus{font-size:64px;font-weight:300;line-height:1}
.field{flex:1;height:74px;border-radius:40px;background:#1d1d1f;display:flex;align-items:center;justify-content:flex-end;padding:0 22px}
.mic{width:84px;height:84px;border-radius:50%;background:#fff;display:grid;place-items:center}
"""

STICKER = '<svg width="40" height="40" viewBox="0 0 24 24"><path d="M5 3h10l4 4v10a4 4 0 0 1-4 4H5a2 2 0 0 1-2-2V5a2 2 0 0 1 2-2z" fill="none" stroke="#fff" stroke-width="1.8"/><path d="M15 3v3a2 2 0 0 0 2 2h2" fill="none" stroke="#fff" stroke-width="1.8"/></svg>'
CAM = '<svg width="56" height="56" viewBox="0 0 24 24"><path d="M4 7h3l2-2.5h6L17 7h3a1 1 0 0 1 1 1v10a1 1 0 0 1-1 1H4a1 1 0 0 1-1-1V8a1 1 0 0 1 1-1z" fill="none" stroke="#fff" stroke-width="1.7" stroke-linejoin="round"/><circle cx="12" cy="13" r="3.6" fill="none" stroke="#fff" stroke-width="1.7"/></svg>'
MIC = '<svg width="44" height="44" viewBox="0 0 24 24"><rect x="9" y="3" width="6" height="11" rx="3" fill="#000"/><path d="M6 11a6 6 0 0 0 12 0M12 17v4" fill="none" stroke="#000" stroke-width="2" stroke-linecap="round"/></svg>'
PHONE = '<svg width="60" height="50" viewBox="0 0 30 24"><path d="M5 3h4l2 5-3 2a12 12 0 0 0 6 6l2-3 5 2v4a2 2 0 0 1-2 2A18 18 0 0 1 3 5a2 2 0 0 1 2-2z" fill="none" stroke="#fff" stroke-width="1.7" stroke-linejoin="round"/><path d="M24 10l3 3 3-3" fill="none" stroke="#fff" stroke-width="1.7" stroke-linecap="round"/></svg>'


def shot(week, rows):
    body = ''.join(f'<div class="sh-l">{r[1]}</div>' if r[0] == 'h' else f'<div class="ex"><b>{r[0]}</b><i>{r[1]}</i></div>' for r in rows)
    return f'<div class="shot"><div class="sh-h"><div class="sh-b">URSA <span>PROTOCOL</span></div><div class="sh-w">{week}</div></div><div class="sh-c">{body}</div></div>'

OK = ' <span class="ok">✓</span>'
PLAN = shot('Tjedan 1 · Dan 1', [('h', 'Trening danas'), ('Potisak s klupe', '4 × 8'), ('Veslanje šipkom', '4 × 10'),
            ('h', 'Prehrana danas'), ('2.350 kcal', '180 g proteina')])
RASPORED = shot('Tvoj tjedan', [('h', 'Trening uz posao'), ('Ponedjeljak', '18:00 · 50 min'), ('Srijeda', '18:00 · 50 min'),
                ('Petak', '17:30 · 45 min')])


def wave(n=34, played=0):
    import math
    return ''.join(f'<i class="{"on" if k < played else ""}" style="height:{int(12 + 34 * abs(math.sin(k * 1.7) * math.cos(k * .45)))}px"></i>' for k in range(n))

# ('in'|'out', tekst, vrijeme) | ('img', html, vrijeme) | ('voice', trajanje, vrijeme)
VARIANTS = {
    'IOS_ODUSTAJES': [
        ('in', 'Bok 👋 Ursa ovdje. Koliko si puta krenuo pa odustao? 😅', '18:02'),
        ('out', 'Previše puta 😂', '18:05'),
        ('in', 'Zato kod mene ne dobiješ još jedan PDF, nego plan za svoje tijelo. I svaki tjedan ti gledam napredak 👇', '18:06'),
        ('img', PLAN, '18:06'),
        ('in', 'Kreni od kviza, 2 min je 👉 <span class="lnk">ursaprotocol.com</span>', '18:07'),
    ],
    'IOS_NEMAMVREMENA': [
        ('out', 'Radim cijeli dan, nemam vremena 😩', '20:13'),
        ('in', 'To mi svi kažu 😄', '20:15'),
        ('in', 'Treba ti 45 do 60 minuta, 3 puta tjedno. Složim ti raspored oko posla:', '20:15'),
        ('img', RASPORED, '20:16'),
        ('out', 'Ok, to mogu 💪', '20:18'),
        ('in', 'Riješi kviz pa krećemo 👉 <span class="lnk">ursaprotocol.com</span>', '20:18'),
    ],
    'IOS_RATE_GARANCIJA': [
        ('out', 'Zanima me, ali sad pred Božić mi je skupo', '19:40'),
        ('in', 'Razumijem. Može na 2 rate 👍', '19:42'),
        ('in', 'I ako pratiš plan i ne vidiš promjenu, vraćam ti cijeli iznos i još 200 € iz svog džepa', '19:42'),
        ('out', 'Ozbiljno? 😳', '19:43'),
        ('in', 'Ozbiljno. Rizik je na meni, ne na tebi.', '19:43'),
        ('in', 'Kreni od kviza od 2 min 👉 <span class="lnk">ursaprotocol.com</span>', '19:44'),
    ],
    'IOS_GLASOVNA': [
        ('out', 'Kako izgleda taj tvoj program?', '16:55'),
        ('voice', '0:31', '16:57'),
        ('in', 'Ukratko: plan treninga i prehrane za tvoje tijelo, ja ti svaki tjedan pregledam napredak i prilagodim plan.', '16:57'),
        ('out', 'Može, gdje krećem?', '16:58'),
        ('in', 'Prvo kviz od 2 min, iz njega vidim odakle krećeš 👉 <span class="lnk">ursaprotocol.com</span>', '16:59'),
    ],
}


def render(name, msgs=None, contact='Ursa', status='Poslovni račun', av='pp', h=1350):
    msgs = msgs or VARIANTS[name]
    parts = []
    for i, m in enumerate(msgs):
        side = 'out' if m[0] == 'out' else 'in'
        nxt = msgs[i + 1] if i + 1 < len(msgs) else None
        nside = None if nxt is None else ('out' if nxt[0] == 'out' else 'in')
        tail = ' tail' if nside != side else ''
        if m[0] == 'img':
            parts.append(f'<div class="m in img{tail}">{m[1]}<span class="t">{m[2]}</span></div>')
        elif m[0] == 'voice':
            parts.append(f'<div class="m in voice{tail}"><div class="vav pp"></div><div class="play"></div>'
                         f'<div style="flex:1"><div class="wave">{wave()}</div><div class="vmeta"><span>{m[1]}</span><span>{m[2]}</span></div></div></div>')
        else:
            parts.append(f'<div class="m {side}{tail}"><span>{m[1]}</span><span class="t">{m[2]}</span></div>')
    k = 96 / 84
    avatar_style = (int(923 * k), int(166 * k), int(135 * k))
    html = f"""<!doctype html><html><head><meta charset="utf-8">
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=block" rel="stylesheet">
<style>{CSS.replace('DOODLE', DOODLE).replace('height:1350px', f'height:{h}px')}{'.chat{justify-content:center;padding-bottom:260px}' if h > 1350 else ''}</style></head><body>
<div class="isl"></div>
<div class="sb"><span>12:40</span><span class="sbr"><span class="sig"><i style="height:9px"></i><i style="height:14px"></i><i style="height:19px"></i><i style="height:25px;opacity:.35"></i></span>5G<span class="bat"><i></i></span></span></div>
<div class="hd"><span class="back"><svg width="30" height="48" viewBox="0 0 15 24"><path d="M12 3 3 12l9 9" fill="none" stroke="#fff" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"/></svg>13</span>
<div class="av {av}"></div><div><div class="nm">{contact}</div><div class="st">{status}</div></div><span class="sp"></span>{PHONE}</div>
<div class="chat"><div class="day">Danas</div>{''.join(parts)}</div>
<div class="ip"><span class="plus">+</span><div class="field">{STICKER}</div>{CAM}<div class="mic">{MIC}</div></div>
</body></html>"""
    p = os.path.join(D, name + '.html')
    open(p, 'w', encoding='utf-8').write(html)
    out = os.path.join(D, 'out', name + ('_4x5.png' if h == 1350 else '_9x16.png'))
    subprocess.run([CHROME, '--headless=new', '--disable-gpu', '--hide-scrollbars', '--virtual-time-budget=6000',
                    '--force-device-scale-factor=1', f'--window-size=1080,{h}', f'--screenshot={out}', 'file://' + p],
                   check=True, capture_output=True)
    print('ok', out)


os.makedirs(os.path.join(D, 'out'), exist_ok=True)
if __name__ == '__main__':
    for n in (sys.argv[1:] or VARIANTS):
        render(n)
