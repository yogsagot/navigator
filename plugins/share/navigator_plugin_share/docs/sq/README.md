# Ndarje në web

Shtojca e ndarjes në web u dërgon skedarë një telefoni, një tableti ose një kompjuteri tjetër në të njëjtin rrjet, pa
kabllo, re apo aplikacione: Navigator i ofron skedarët në një faqe web të përkohshme dhe pajisja tjetër e hap duke
skanuar një kod QR.

## Ndarja

Zgjidhni skedarë (dhe dosje) dhe zgjidhni `Mjetet > Shtojcat > Ndarje në web...`, ose *Ndaj në rrjet...* në menynë e
klikimit të djathtë (nën *Shtojcat*). Hapet një dritare me:

- një kod QR: skanojeni me kamerën e telefonit për të hapur faqen;
- adresën, për ta shkruar në shfletuesin e një kompjuteri tjetër (*Kopjo adresën* e vendos në kujtesë);
- sa herë është shkarkuar diçka, në titull dhe pranë adresës.

Faqja rendit atë që ndahet: çdo skedar për t'u shkarkuar, çdo dosje si një zip i asaj që ka brenda, dhe, kur ka më
shumë se një, gjithçka si një zip i vetëm. Mbyllni dritaren, ose shtypni *Ndalo ndarjen*, për ta përfunduar ndarjen;
ajo përfundon edhe kur Navigator mbyllet. Mund të vazhdoni të punoni në Navigator ndërkohë që ndan.

## Çfarë duhet ditur për sigurinë

- Adresa përmban një kod të rastësishëm. Një pajisje pa të — ose me një të gabuar — merr *not found*, dhe asgjë tjetër
  nuk ofrohet kurrë: vetëm ajo që zgjodhët, kurrë skedarë të tjerë të kompjuterit. Një lidhje brenda një dosjeje të
  ndarë që të çon jashtë saj lihet jashtë zip-it të saj.
- Ndarja është vetëm në rrjetin lokal dhe zgjat vetëm sa është e hapur dritarja e saj.
- Faqja është HTTP i thjeshtë, jo HTTPS: kushdo në të njëjtin rrjet që e sheh adresën mund t'i marrë skedarët.
  Përdoreni në një rrjet që i besoni (në shtëpi, jo në Wi-Fi-në e një kafeneje).
- Një mur mbrojtës në këtë kompjuter mund t'i mbajë jashtë pajisjet e tjera: lejoni portën që shfaqet në adresë, ose
  caktoni një portë fikse (më poshtë) dhe lejoni atë.

## Marrja e skedarëve

Me `allow_upload` të ndezur, faqja ka edhe *Send files here* („Dërgo skedarë këtu“): skedarët e dërguar nga telefoni
përfundojnë në dosjen e panelit, me emrat e tyre (të numëruar nëse emri është i zënë), secili jo më i madh se kufiri.
I fikur në fillim.

## Cilësimet

Në `navigator.ini`, nën `[plugin_share]`:

| Cilësimi | Çfarë bën |
|---|---|
| `allow_upload` | Faqja pranon skedarët që i dërgohen (i fikur në fillim) |
| `max_upload_mib` | Skedari më i madh që mund të dërgohet, në MiB (2048) |
| `address` | Adresa ku bëhet ndarja; bosh, adresa e këtij kompjuteri në rrjetin lokal |
| `port` | Porta; 0 (në fillim), çdo portë e lirë |

Kodi QR ka nevojë për paketën Python `segno`; pa të dritarja shfaq vetëm adresën.
