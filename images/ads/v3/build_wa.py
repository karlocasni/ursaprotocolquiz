"""WhatsApp-izgled kreative (ilustracija razgovora), 4 verzije, 1080x1350. python3 build_wa.py [IME ...]"""
import os, sys, subprocess

D = os.path.dirname(os.path.abspath(__file__))
CHROME = '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome'

THEMES = {
    'dark': dict(bg='#0b141a', bar='#1f2c34', txt='#e9edef', sub='#8696a0', inb='#202c33', outb='#005c4b',
                 doodle='rgba(255,255,255,.045)', input='#2a3942', pill='#182229', pilltxt='#ffd279', time='rgba(233,237,239,.6)'),
    'light': dict(bg='#efeae2', bar='#f0f2f5', txt='#111b21', sub='#667781', inb='#ffffff', outb='#d9fdd3',
                  doodle='rgba(0,0,0,.05)', input='#ffffff', pill='#ffeecd', pilltxt='#54656f', time='#667781'),
}

ICON = {
    'back': '<svg width="34" height="34" viewBox="0 0 24 24"><path d="M15 4 7 12l8 8" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"/></svg>',
    'video': '<svg width="44" height="44" viewBox="0 0 24 24"><rect x="2" y="6" width="13" height="12" rx="3" fill="none" stroke="currentColor" stroke-width="2"/><path d="m15 10 6-3.5v11L15 14" fill="none" stroke="currentColor" stroke-width="2" stroke-linejoin="round"/></svg>',
    'call': '<svg width="40" height="40" viewBox="0 0 24 24"><path d="M5 3h4l2 5-3 2a12 12 0 0 0 6 6l2-3 5 2v4a2 2 0 0 1-2 2A18 18 0 0 1 3 5a2 2 0 0 1 2-2z" fill="none" stroke="currentColor" stroke-width="2" stroke-linejoin="round"/></svg>',
    'emoji': '<svg width="40" height="40" viewBox="0 0 24 24"><circle cx="12" cy="12" r="9.5" fill="none" stroke="currentColor" stroke-width="1.8"/><circle cx="9" cy="10" r="1.2" fill="currentColor"/><circle cx="15" cy="10" r="1.2" fill="currentColor"/><path d="M8 14.5a4.5 4.5 0 0 0 8 0" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round"/></svg>',
    'clip': '<svg width="38" height="38" viewBox="0 0 24 24"><path d="m20 11-8 8a5 5 0 0 1-7-7l8-8a3.5 3.5 0 0 1 5 5l-8 8a2 2 0 0 1-3-3l7-7" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round"/></svg>',
    'cam': '<svg width="40" height="40" viewBox="0 0 24 24"><path d="M4 7h3l2-2.5h6L17 7h3a1 1 0 0 1 1 1v10a1 1 0 0 1-1 1H4a1 1 0 0 1-1-1V8a1 1 0 0 1 1-1z" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linejoin="round"/><circle cx="12" cy="13" r="3.6" fill="none" stroke="currentColor" stroke-width="1.8"/></svg>',
    'mic': '<svg width="40" height="40" viewBox="0 0 24 24"><rect x="9" y="3" width="6" height="11" rx="3" fill="#fff"/><path d="M6 11a6 6 0 0 0 12 0M12 17v4" fill="none" stroke="#fff" stroke-width="2" stroke-linecap="round"/></svg>',
}

DOODLE = ("<svg xmlns='http://www.w3.org/2000/svg' width='140' height='140' viewBox='0 0 140 140' fill='none' stroke='{c}' stroke-width='2'>"
          "<circle cx='20' cy='22' r='9'/><path d='M60 15h18v14H60z'/><path d='M110 18l8 8-8 8-8-8z'/>"
          "<path d='M18 80c6-10 14-10 20 0'/><circle cx='75' cy='75' r='5'/><path d='M100 70h22M111 59v22'/>"
          "<path d='M25 120l6-10 6 10z'/><path d='M62 118q8-12 16 0'/><rect x='102' y='108' width='16' height='16' rx='4'/></svg>")


def css(t):
    doodle = DOODLE.format(c=t['doodle']).replace('#', '%23')
    return f"""
*{{box-sizing:border-box;margin:0;padding:0}}
html,body{{width:1080px;height:1350px;overflow:hidden}}
body{{font-family:'Inter',Helvetica,Arial,sans-serif;background:{t['bg']};color:{t['txt']};position:relative}}
.sb{{height:58px;background:{t['bar']};display:flex;justify-content:space-between;align-items:center;padding:0 46px;font-size:27px;font-weight:600}}
.sb .r{{display:flex;gap:12px;align-items:center;font-size:22px}}
.bat{{width:46px;height:22px;border:2.5px solid currentColor;border-radius:6px;position:relative;padding:2px}}
.bat i{{display:block;height:100%;width:78%;background:currentColor;border-radius:2px}}
.hd{{height:118px;background:{t['bar']};display:flex;align-items:center;gap:18px;padding:0 30px;border-bottom:1px solid rgba(134,150,160,.18)}}
.hd .ic{{color:{t['sub']};display:flex}}
.av{{width:82px;height:82px;border-radius:50%;overflow:hidden;background:#7d8b93;display:grid;place-items:center;font-size:38px;font-weight:700;color:#fff;flex:none}}
.av img{{width:100%;height:100%;object-fit:cover;object-position:50% 6%}}
.nm{{font-size:36px;font-weight:600}}.st{{font-size:24px;color:{t['sub']};margin-top:2px}}
.sp{{flex:1}}
.chat{{position:absolute;top:176px;bottom:118px;left:0;right:0;padding:18px 30px;display:flex;flex-direction:column;gap:9px;
 background:{t['bg']} url("data:image/svg+xml,{doodle}") 0 0/140px 140px;overflow:hidden}}
.pill{{align-self:center;background:{t['pill']};color:{t['pilltxt']};font-size:22px;padding:8px 20px;border-radius:12px;margin:2px 0 6px;text-align:center}}
.day{{align-self:center;background:{t['inb']};color:{t['sub']};font-size:22px;padding:6px 18px;border-radius:10px;box-shadow:0 1px 1px rgba(0,0,0,.12)}}
.m{{max-width:80%;font-size:31px;line-height:1.3;padding:11px 20px 28px;border-radius:16px;position:relative;box-shadow:0 1px 1px rgba(0,0,0,.13)}}
.m .t{{position:absolute;right:16px;bottom:6px;font-size:20px;color:{t['time']}}}
.in{{align-self:flex-start;background:{t['inb']};border-top-left-radius:3px}}
.out{{align-self:flex-end;background:{t['outb']};border-top-right-radius:3px}}
.in.first:before,.out.first:before{{content:'';position:absolute;top:0;width:0;height:0;border:12px solid transparent}}
.in.first:before{{left:-11px;border-top-color:{t['inb']};border-right-color:{t['inb']}}}
.out.first:before{{right:-11px;border-top-color:{t['outb']};border-left-color:{t['outb']}}}
.out .t:after{{content:' ✓✓';color:#53bdeb;letter-spacing:-3px}}
.m a{{color:#53bdeb;text-decoration:underline}}
.img{{padding:6px 6px 28px;width:540px}}
.gap{{height:6px}}
.ip{{position:absolute;bottom:0;left:0;right:0;height:118px;background:{t['bar']};display:flex;align-items:center;gap:14px;padding:0 22px}}
.field{{flex:1;height:78px;background:{t['input']};border-radius:40px;display:flex;align-items:center;gap:18px;padding:0 24px;color:{t['sub']};font-size:30px}}
.field .sp{{flex:1}}
.micb{{width:78px;height:78px;border-radius:50%;background:#00a884;display:grid;place-items:center;flex:none}}
/* screenshot iz aplikacije */
.shot{{border-radius:11px;overflow:hidden;background:#111214;color:#fff}}
.sh-h{{background:#18191b;padding:14px 18px;display:flex;align-items:center;justify-content:space-between}}
.sh-b{{font-weight:800;letter-spacing:.12em;font-size:20px}}.sh-b span{{color:#f2b632}}
.sh-w{{font-size:18px;color:#9a978f}}
.sh-c{{padding:10px 18px 12px;display:grid;gap:4px}}
.sh-l{{font-size:18px;color:#f2b632;font-weight:700;letter-spacing:.06em;text-transform:uppercase;margin-top:4px}}
.ex{{display:flex;justify-content:space-between;font-size:22px;padding:6px 0;border-bottom:1px solid #26272a}}
.ex b{{font-weight:600}}.ex i{{font-style:normal;color:#9a978f}}
.ok{{color:#3ecf8e}}
.coach{{display:flex;gap:12px;align-items:flex-start;background:#1d1b14;border:1px solid #3a3424;border-radius:10px;padding:10px 12px;margin-top:6px}}
.coach img{{width:44px;height:44px;border-radius:50%;object-fit:cover;object-position:50% 6%;flex:none}}
.coach p{{font-size:19px;line-height:1.3;color:#e9e6dc}}.coach p b{{color:#f2b632}}
"""


def shot(week, rows, coach=None):
    body = ''.join(f'<div class="sh-l">{r[1]}</div>' if r[0] == 'h' else
                   f'<div class="ex"><b>{r[0]}</b><i>{r[1]}</i></div>' for r in rows)
    c = f'<div class="coach"><img src="ursa-hero.png"><p><b>Ursa:</b> {coach}</p></div>' if coach else ''
    return (f'<div class="shot"><div class="sh-h"><div class="sh-b">URSA <span>PROTOCOL</span></div>'
            f'<div class="sh-w">{week}</div></div><div class="sh-c">{body}{c}</div></div>')

OK = ' <span class="ok">✓</span>'
SHOT_TRENING = shot('Tjedan 3 · Dan 2', [('h', 'Trening danas'), ('Potisak s klupe', '4 × 8' + OK),
                    ('Veslanje šipkom', '4 × 10' + OK), ('h', 'Prehrana danas'), ('2.350 kcal', '180 g proteina')],
                    'Dobar tjedan. Od ponedjeljka dižemo kilažu na potisku.')
SHOT_PREHRANA = shot('Tjedan 2 · Prehrana', [('h', 'Obroci danas'), ('Doručak', 'jaja, kruh, voće' + OK),
                     ('Ručak', 'piletina, riža, salata' + OK), ('Večera', 'tuna, krumpir'), ('h', 'Ukupno'), ('2.200 kcal', '170 g proteina')],
                     'Zamijenio sam ti večeru, piši ako ti nešto ne paše.')
SHOT_RASPORED = shot('Tvoj tjedan', [('h', 'Trening uz posao'), ('Ponedjeljak', '18:00 · 50 min' + OK),
                     ('Srijeda', '18:00 · 50 min' + OK), ('Petak', '17:30 · 45 min'), ('Subota', 'po želji · 45 min')],
                     'Složio sam ti tri treninga nakon posla. Ako tjedan zakaže, javi pa prilagodimo.')

# (ime, tema, kontakt, avatar slika ili slovo, status, poruke)
VARIANTS = {
    'WA_STOCAMIJENJAS': ('dark', 'Marko', 'M', 'na mreži', [
        ('in', 'Brate, što radiš drugačije ovaj put? 😄', '19:02'),
        ('out', 'Upisao sam se kod Urse 💪 Složio mi je plan baš za moje tijelo:', '19:04'),
        ('img', SHOT_TRENING, '19:04'),
        ('out', 'Svaki tjedan pregleda napredak i prilagodi plan.', '19:05'),
        ('in', 'Ja uvijek odustanem nakon 2 tjedna 😩', '19:07'),
        ('out', 'Riješi njegov kviz, 2 min je 👉 <a>ursaprotocol.com</a>', '19:08'),
    ]),
    'WA_BUREK': ('light', 'Ivan (posao)', 'I', 'na mreži', [
        ('in', 'Više ne jedeš burek za doručak? 😂 Kakva je to dijeta?', '08:41'),
        ('out', 'Nije dijeta. Ursa mi je složio prehranu, jedem normalnu hranu, samo znam koliko 👇', '08:44'),
        ('img', SHOT_PREHRANA, '08:44'),
        ('in', 'A ja svaki ponedjeljak krenem ispočetka 🙈', '08:46'),
        ('out', 'Kreni od njegovog kviza, 2 min 👉 <a>ursaprotocol.com</a>', '08:47'),
    ]),
    'WA_NEMAMVREMENA': ('light', 'Tomislav', 'T', 'piše...', [
        ('in', 'Ja nemam vremena za to, radim do 5 svaki dan', '20:13'),
        ('out', 'Ni ja nemam. Zato mi je Ursa složio raspored oko posla:', '20:15'),
        ('img', SHOT_RASPORED, '20:15'),
        ('out', '45 do 60 minuta, 3 puta tjedno. To je sve.', '20:16'),
        ('in', 'Ok to bi i ja mogao 🤔 gdje se to upisuje?', '20:18'),
        ('out', 'Prvo riješi kviz od 2 min 👉 <a>ursaprotocol.com</a>', '20:18'),
    ]),
    'WA_URSA_CHECKIN': ('dark', 'Stjepan Ursa', 'IMG', 'na mreži', [
        ('out', 'Evo tjedni izvještaj 📋 Svi treninzi odrađeni, prehrana 6 od 7 dana', '21:30'),
        ('in', 'Tako je! 💪 Vidim da ti je potisak krenuo gore', '21:42'),
        ('in', 'Od ponedjeljka ti dižem kilažu i mijenjam ti večeru, poslao sam ti novi plan 👇', '21:42'),
        ('img_in', SHOT_TRENING, '21:43'),
        ('out', 'Prvi put da netko stvarno prati što radim 🙏', '21:45'),
        ('in', 'Zato i radimo zajedno. Nastavljamo 🔥', '21:46'),
    ]),
}


def render(name):
    theme, contact, av, status, msgs = VARIANTS[name]
    t = THEMES[theme]
    avatar = '<div class="av"><img src="ursa-hero.png"></div>' if av == 'IMG' else f'<div class="av">{av}</div>'
    parts, prev = [], None
    for m in msgs:
        side = 'out' if m[0] in ('out', 'img') else 'in'
        first = ' first' if side != prev else ''
        if side != prev and prev is not None:
            parts.append('<div class="gap"></div>')
        prev = side
        if m[0] in ('img', 'img_in'):
            parts.append(f'<div class="m {side} img{first}">{m[1]}<span class="t">{m[2]}</span></div>')
        else:
            parts.append(f'<div class="m {side}{first}"><span>{m[1]}</span><span class="t">{m[2]}</span></div>')
    html = f"""<!doctype html><html><head><meta charset="utf-8">
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=block" rel="stylesheet">
<style>{css(t)}</style></head><body>
<div class="sb"><span>9:41</span><span class="r">5G <span class="bat"><i></i></span></span></div>
<div class="hd"><span class="ic">{ICON['back']}</span>{avatar}<div><div class="nm">{contact}</div><div class="st">{status}</div></div>
<span class="sp"></span><span class="ic">{ICON['video']}</span><span class="ic" style="margin-left:22px">{ICON['call']}</span></div>
<div class="chat"><div class="day">Danas</div><div class="pill">Ilustracija razgovora · ursaprotocol.com</div>{''.join(parts)}</div>
<div class="ip"><div class="field"><span>{ICON['emoji']}</span><span>Poruka</span><span class="sp"></span><span>{ICON['clip']}</span><span>{ICON['cam']}</span></div><div class="micb">{ICON['mic']}</div></div>
</body></html>"""
    p = os.path.join(D, name + '.html')
    open(p, 'w', encoding='utf-8').write(html)
    out = os.path.join(D, 'out', name + '_4x5.png')
    subprocess.run([CHROME, '--headless=new', '--disable-gpu', '--hide-scrollbars', '--virtual-time-budget=6000',
                    '--force-device-scale-factor=1', '--window-size=1080,1350', f'--screenshot={out}', 'file://' + p],
                   check=True, capture_output=True)
    print('ok', out)


os.makedirs(os.path.join(D, 'out'), exist_ok=True)
for n in (sys.argv[1:] or VARIANTS):
    render(n)
