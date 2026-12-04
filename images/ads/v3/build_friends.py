"""iPhone WhatsApp razgovor dvojice prijatelja: jedan se čudi kako se drugi nabildao, ovaj preporuči Ursu.
python3 build_friends.py [IME ...]"""
import sys
from build_ios import render

L = '<span class="lnk">ursaprotocol.com</span>'
FRIENDS = {
    'FR_INSTAGRAM': ('Marko', [
        ('out', 'Brate jesi to ti na Instagramu?? 😳', '21:04'),
        ('in', 'Haha ja 😅', '21:06'),
        ('out', 'Kako si se tako nabildao? Prošle zime si bio punašniji od mene', '21:06'),
        ('in', 'Ursa protocol. Plan treninga i prehrane za mene, a svaki tjedan mi gleda napredak 😂', '21:08'),
        ('out', 'Koliko treninga tjedno?', '21:09'),
        ('in', '3 puta, oko sat vremena. Kreni od kviza 👉 ' + L, '21:10'),
    ]),
    'FR_NEPREPOZNAO': ('Ivan', [
        ('out', 'Stari, jučer te nisam prepoznao u gradu 😂', '19:22'),
        ('in', 'Haha svi mi to kažu', '19:25'),
        ('out', 'Ozbiljno, bio si deblji od mene. Šta si radio?', '19:25'),
        ('in', 'Upisao sam se kod Urse. Plan prehrane i treninga za moje tijelo', '19:27'),
        ('out', 'Ja sam probao 100 dijeta, ništa 😩', '19:27'),
        ('in', 'I ja. Razlika je što ti Ursa svaki tjedan pregleda napredak i prilagodi plan', '19:28'),
        ('in', 'Riješi kviz od 2 min 👉 ' + L, '19:28'),
    ]),
    'FR_SAKO': ('Dario', [
        ('out', 'Vidio sam slike sa svadbe. Odakle ti ruke 💪😳', '22:41'),
        ('in', 'Hahaha napokon se vidi trud', '22:43'),
        ('out', 'Lani si jedva zakopčao sako 😂', '22:43'),
        ('in', 'Istina 😅 Sad mi je prevelik', '22:44'),
        ('out', 'Daj reci šta si radio, moram i ja', '22:44'),
        ('in', 'Ursa protocol. Plan treninga i prehrane, a on ti svaki tjedan gleda napredak', '22:46'),
        ('in', 'Ako ne vidiš rezultat, vrati ti lovu + 200 € 👉 ' + L, '22:46'),
    ]),
}

for n in (sys.argv[1:] or FRIENDS):
    contact, msgs = FRIENDS[n]
    render(n, msgs, contact=contact, status='na mreži', av='def')
    render(n, msgs, contact=contact, status='na mreži', av='def', h=1920)
