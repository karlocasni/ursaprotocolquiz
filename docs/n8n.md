# n8n: Ursa Tracking (Meta CAPI + abandon sekvence)

Workflow: `n8n/ursa-tracking.json`. Ugovor (payload, eventi, tablica sekvenci): `docs/tracking.md`.
U datoteci nema nijednog tokena ni ključa. Sve tajne žive samo u n8n credentialima.

## Što radi

1. **Webhook** `POST /webhook/ursa-capi` odmah vraća 200 bez tijela. Tijelo je form-urlencoded s poljem `payload` (JSON).
2. **Config** drži konstante, **Parse payload** čita JSON, hashira email i ime (SHA-256), uzima IP iz `x-forwarded-for`
   i slaže sve ostalo. Prihvaća samo `Lead` i `InitiateCheckout`; sve drugo tiho odbacuje.
3. **Meta CAPI** šalje event s istim `event_name` i `event_id` kao pixel (dedup). Ako Meta vrati grešku, mailovi idu dalje,
   a greška ostaje vidljiva u Executions.
4. **Lead**: čeka 1 h → nema `vsl_viewed` → mail s linkom na VSL. Čeka još 23 h →
   ima `vsl_checkout_clicked` ili `purchase` → stop; ima `vsl_50` → poruka u Slack `#ursa-ads` (bez maila, javljaš se ručno);
   gledao manje od 50 % → mail s jednim pitanjem o cilju; nije gledao ni nakon prvog maila → ništa.
5. **InitiateCheckout s emailom**: 1 h bez `purchase` → mail 1; još 23 h bez `purchase` → mail 2. Bez emaila samo CAPI.

Zaštite:

- Bez ispravnog emaila nema mailova ni Slacka, samo CAPI.
- Webhook je javan, pa se mail šalje samo ako PostHog za taj email zaista ima `quiz_completed` (Lead) odnosno
  `vsl_checkout_clicked` (checkout). Tako nitko ne može preko webhooka slati naše mailove na tuđe adrese.
- Ako PostHog upit ne uspije, izvršenje pada i **ništa se ne šalje** (bolje nego pisati nekome tko je već kupio).
- Isti email u istom toku unutar 48 h pokreće sekvencu samo jednom (CAPI ide svaki put).
- Adrese iz `STOP_EMAILS` nikad ne dobivaju mail.

## 1. Import

1. n8n (egzosfera.app.n8n.cloud) → **Workflows** → **Add workflow** → izbornik `…` → **Import from File** →
   odaberi `n8n/ursa-tracking.json`.
2. Spremi (`Ctrl/Cmd + S`). Workflow je uvezen kao neaktivan.

## 2. Credentials (Settings → Credentials → Add credential)

Imena neka budu točno ovakva, onda ih nodovi lakše nađu. Nakon importa otvori svaki crveni node i odaberi credential.

| Ime | Tip u n8n-u | Polja | Gdje dobiti vrijednost | Nodovi |
| --- | --- | --- | --- | --- |
| `Meta CAPI token` | **Query Auth** | Name: `access_token`, Value: token | Meta Events Manager → tvoj dataset (pixel) → **Settings** → **Conversions API** → **Generate access token** | `Meta CAPI` |
| `PostHog personal API key` | **Header Auth** | Name: `Authorization`, Value: `Bearer <phx_ključ>` | PostHog (EU) → avatar → **Settings** → **Personal API keys** → **Create**. Scope: projekt Ursa, **Query: Read** (ako upit vrati 403, dodaj i **Person: Read**) | 4× `… PostHog check …` |
| `Resend` (postojeći credential **Ursa**, tip Resend API — već spojen) | **Header Auth** | Name: `Authorization`, Value: `Bearer <re_ključ>` | resend.com → **API Keys**. Ako već postoji credential iz email sekvence (`Resend` ili `Authorization Resend`), samo ga odaberi | 4× `… email …` |
| `Slack` (postojeći credential **SLACK_BOT** — već spojen) | **Slack API** (Access Token) | Access Token: `xoxb-…` | api.slack.com/apps → tvoja aplikacija → **OAuth & Permissions** → Bot Token Scopes: `chat:write` → **Install to Workspace** → kopiraj *Bot User OAuth Token*. U Slacku u `#ursa-ads` upiši `/invite @ImeAplikacije` | `Slack: novi lead`, `Slack: javi se ručno`, `Slack: checkout bez kupnje` |

Pošiljatelj mailova je `Ursa <ursa@nemaneide.com>` (isto kao postojeća sekvenca), domena mora biti verificirana u Resendu.

## 3. Config node

Otvori node **Config** i upiši:

| Polje | Vrijednost |
| --- | --- |
| `META_PIXEL_ID` | već upisano: `1375315374544689` (dataset "Ursa Protocol (ursaprotocol.com)"). Dok je `SET_ME`, CAPI se preskače. |
| `META_API_VERSION` | `v26.0` (ne diraj dok Meta ne ugasi verziju) |
| `META_TEST_EVENT_CODE` | prazno. Samo za testiranje: kod iz Events Manager → **Test events** (npr. `TEST12345`). Poslije obavezno obrisati. |
| `POSTHOG_PROJECT_ID` | već upisano: `367703`. Dok je `SET_ME`, nema mailova ni Slacka. |
| `POSTHOG_HOST` | `https://eu.posthog.com` |
| `SLACK_CHANNEL` | `ursa-odobrenje` (više se ne koristi u ovom workflowu) |
| `SLACK_ADS_CHANNEL` | `ursa-ads`: svi Slack alerti iz ovog workflowa (novi lead, 24 h, checkout bez kupnje) |
| `EMAIL_FROM` | `Ursa <ursa@nemaneide.com>` |
| `STOP_EMAILS` | prazno; tu upisuješ adrese onih koji odgovore STOP, odvojene zarezom |
| `URSA_PHONE` | Ursin broj za poziv i WhatsApp u svakom mailu (prije potpisa). U repou prazno, u živom n8n-u upisan. Prazno = mailovi bez tog reda. |

Odgovori na mailove (pitanja, STOP) stižu u `ursa@nemaneide.com`. STOP se ne obrađuje automatski: adresu dodaj u `STOP_EMAILS`.

## 4. Test na sebi

Frontend šalje na produkcijski URL (`/webhook/ursa-capi`), pa je najlakše testirati s aktivnim workflowom i skraćenim čekanjem.

1. U **Config** upiši `META_TEST_EVENT_CODE` (Events Manager → Test events).
2. Privremeno skrati čekanja: u `Lead: wait 1h` i `Lead: wait 23h` (ili u `Checkout: wait …` za checkout tok)
   stavi **Amount** `2`, **Unit** `Minutes`. Spremi i uključi workflow (vidi korak 5).
3. Na ursaprotocol.com prođi quiz sa svojim emailom. Za svaki novi test koristi novu adresu, npr. `ime+test1@gmail.com`,
   jer isti email unutar 48 h ne pokreće sekvencu ponovno.
4. Provjeri:
   - Events Manager → Test events: `Lead` mora biti **jedan** event s oznakom *Deduplicated* (Browser + Server).
   - n8n → **Executions**: izvršenje je u stanju *Waiting*.
   - Ne otvaraj VSL → nakon ~2 min stiže mail „jesi stigao/stigla pogledati?“ s linkom (`utm_source=email…`).
   - Za drugi korak: otvori VSL i pogledaj malo (ispod 50 %) → nakon drugog čekanja stiže mail s pitanjem o cilju.
     Pogledaj više od pola → umjesto maila poruka u `#ursa-ads`. Klikni checkout → ništa.
   - Checkout tok: s emailom iz quiza klikni checkout i ne plati → mail 1, pa mail 2.
5. Kad sve radi: vrati čekanja na **1 hour** i **23 hours**, obriši `META_TEST_EVENT_CODE`, spremi.
   Izvršenja koja već čekaju zadržavaju postavke s kojima su krenula.

Bez aktivacije (samo jedan poziv): klikni **Execute workflow** (webhook sluša na test URL-u) i pošalji:

```bash
curl -X POST 'https://egzosfera.app.n8n.cloud/webhook-test/ursa-capi' \
  --data-urlencode 'payload={"event_name":"Lead","event_id":"test-'"$(date +%s)"'","event_time":'"$(date +%s)"',"event_source_url":"https://ursaprotocol.com/","user_agent":"curl-test","email":"TVOJ@EMAIL.hr","first_name":"Ime","quiz":{"gender":"Muško","goal":"test"},"vsl_url":"https://ursaprotocol.com/vsl.html?name=Ime","custom_data":{"content_name":"quiz"}}'
```

Mail ide samo ako taj email već ima `quiz_completed` u PostHogu (prođi quiz s njim barem jednom).

## 5. Aktivacija

Gore desno prebaci **Inactive → Active** (u novijim verzijama gumb **Publish**). Tek tada radi
`https://egzosfera.app.n8n.cloud/webhook/ursa-capi`. Čekanja od 1 h i 23 h n8n Cloud sprema u bazu, pa prežive restart.

## Ako nešto ne radi

- **Nema CAPI eventa**: `META_PIXEL_ID` je još `SET_ME`, ili token nema prava. Otvori izvršenje → node `Meta CAPI` → odgovor Mete.
- **Nikad ne stiže mail**: otvori `… read check …` u izvršenju. `stop_unverified` znači da PostHog za taj email ne nalazi
  `quiz_completed` / `vsl_checkout_clicked` (provjeri da quiz radi `posthog.identify(email)`).
- **Izvršenje pada na `… PostHog check …`**: krivi `POSTHOG_PROJECT_ID`, ključ bez scopea *Query: Read*, ili krivi host.
- **Slack greška `not_in_channel` ili `channel_not_found`**: kanal `#ursa-ads` mora postojati i bot mora biti u njemu (`/invite @ImeAplikacije`). Slack čvorovi imaju *On Error → Continue*, pa greška u Slacku ne zaustavlja mailove ni CAPI.

## Slack `#ursa-ads` (od 27. 11. 2026.)

Sve obavijesti o leadovima iz oglasa idu u `#ursa-ads`, a `#ursa-odobrenje` ostaje za kupnje (Apps Script).

| Čvor | Kada | Što piše |
| --- | --- | --- |
| `Slack: novi lead` | odmah kad netko ostavi email u kvizu | ime, spol, dob, mobitel, email, cilj, tip tijela, motivacija, problem, što je probao/la, prehrana, strah, oglas, link na osobu u PostHogu |
| `Slack: javi se ručno` | 24 h nakon kviza, odgledao/la više od pola VSL-a, bez checkouta | isto + poziv da se javiš ručno |
| `Slack: checkout bez kupnje` | 1 h nakon klika na checkout, bez kupnje | mobitel, email, paket, oglas, PostHog |

Testni leadovi s adresama iz `STOP_EMAILS` ne šalju obavijest o novom leadu.

## Workflow "Ursa: dnevni mail leadova" (od 28. 11. 2026., `n8n/ursa-dnevni-mail-leadova.json`)

Ursa ne prati Slack, pa leadove iz oglasa dobiva na mail.

- **Kada:** svako jutro u 9:00 (Europe/Zagreb), za prethodni dan. Ručni okidač **Ručno: svi leadovi od starta** šalje sve od 26. 11. 2026. (tako je poslan prvi mail, 28. 11.).
- **Odakle:** PostHog. Leadovi su `quiz_completed` s `utm_medium = paid_social` (ili `$initial_utm_medium`), a statusi su `vsl_50`, `vsl_checkout_clicked`, `purchase` i `vsl_whatsapp_clicked`.
- **Izgled:** prvo leadovi s mobitelom (kartica s brojem za poziv, WhatsApp linkom, emailom i odgovorima), pa zainteresirani bez broja (pola videa ili checkout), pa ostali. Unutar grupe najtopliji su na vrhu. Prilog `leadovi.csv` (separator `;`, UTF-8) otvara se u Excelu.
- **Primatelji:** `EMAIL_TO` u Configu. U repou je prazan jer je repo javan; pravi primatelji (Ursa i vlasnik) upisani su samo u n8n.
- Šalje se preko Resenda (credential **Ursa**) s `ursa@nemaneide.com`.

## Mailovi A, B, C bez linkova (30. 11. 2026.)

Testni Mail A s linkovima završio je u Gmailovom Spamu. Mailovi A (1 h nakon kviza), B (24 h) i C (1 h nakon checkouta) sada idu kao **čisti tekst bez ijednog linka** (bez HTML dijela). Ursin broj je u tekstu, a Mail A umjesto linka na plan traži odgovor ("odgovori i poslat ću ti plan"). Odgovori grade ugled pošiljatelja. Mail D (24 h nakon checkouta) i dalje ima link na plan.

## Obavijest o kliku na checkout (30. 11. 2026.)

Čim netko klikne checkout na VSL-u, n8n odmah šalje mail Ursi i vlasniku (Config `ALERT_EMAILS`, u repou prazan jer je repo javan): ime, mobitel s linkom za poziv, gumb "Otvori WhatsApp s napisanom porukom", email, paket i odgovori iz kviza (`Checkout: kviz odgovori` dohvaća ih iz PostHoga po emailu). U mailu piše da se pričeka 10–15 minuta prije poziva jer osoba možda baš plaća. Postojeći tok (mail C nakon 1 h, mail D nakon 24 h, Slack) ostaje isti.

## Odgovori na mailove idu Ursi (30. 11. 2026.)

`ursa@nemaneide.com` nema sandučić (MX je na Zohu, ali korisnik ne postoji), pa bi se odgovori leadova vraćali. Mailovi A–D sad imaju `reply_to` iz Config `REPLY_TO` (Ursin Gmail; u repou prazno jer je repo javan), a `List-Unsubscribe` mailto ide na istu adresu. Slanje i dalje ide preko Resenda.

## Slanje s ursaprotocol.com (30. 11. 2026.)

Svi mailovi (A–D leadovima, jutarnji popis leadova, obavijest o checkoutu) šalju se s `ursa@ursaprotocol.com` preko Resenda. Domena je dodana u Resend (regija eu-west-1) i potvrđena; DNS kod Porkbuna: `resend._domainkey` (DKIM), `send` MX + SPF TXT, `rsend` CNAME, `_dmarc` (`p=none`).

mail-tester.com: **10/10** bez Reply-To, **7,3/10** s Gmail Reply-To (SpamAssassin `FREEMAIL_FORGED_REPLYTO`, −2,5). Dok `ursa@ursaprotocol.com` nema prosljeđivanje na Ursin Gmail (Porkbun → Email Forwarding), `REPLY_TO` ostaje Gmail da se odgovori ne izgube. Kad se prosljeđivanje postavi: `REPLY_TO` isprazniti u n8n Configu i ponoviti test na mail-testeru.

## Jedan link po mailu (1. 12. 2026., odluka vijeća)

Svi mailovi leadovima su čisti tekst (bez HTML-a), najviše jedan link, uvijek na istu domenu kao pošiljatelj ili wa.me:
- A (1 h, nije otvorio VSL): `https://ursaprotocol.com/vsl.html?utm_source=email&utm_campaign=mail_a`
- B (24 h, < pola videa): bez linka, traži odgovor
- C (1 h nakon checkouta): wa.me link na Ursin WhatsApp
- D (24 h nakon checkouta): `https://ursaprotocol.com/vsl.html?utm_source=email&utm_campaign=mail_d`, WhatsApp samo kao broj

Resend click/open tracking je isključen za obje domene (linkovi se ne prepisuju). Link iz maila otvara VSL bez osobnih parametara iz kviza.
