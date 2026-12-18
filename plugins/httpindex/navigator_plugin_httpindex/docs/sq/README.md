# Dosjet HTTP

Shtojca Dosjet HTTP hap në një panel listimin e një dosjeje nga një server uebi: faqet që Apache, nginx, lighttpd,
Caddy ose `python -m http.server` krijojnë për një dosje, si pasqyra e një shpërndarjeje, shkarkimet e një serveri
ndërtimi ose dosja e përbashkët e një kolegu. Skedarët e tyre listohen si ata të një dosjeje. `F3` shfaq një
skedar, `F5` kopjon skedarë te paneli tjetër, dhe `Enter` hyn në një dosje.

## Hapja

- `Mjetet > Lidhje > Dosje HTTP...`, ose *Dosje HTTP...* nën *Lidhja* në listën `Alt+F1`/`Alt+F2`: shkruani
  adresën, si `https://mirror.example.org/pub/`.
- Në rreshtin e komandave në nisje: `nav https://mirror.example.org/pub/`.

`Alt+H` (Shkëputu) e mbyll, ashtu si çdo lidhje.

## Çfarë shfaqet

Emrat vijnë nga hiperlidhjet e faqes: çdo hiperlidhje drejt diçkaje në atë dosje është një zë, dhe një që mbaron me
`/` është dosje. Hiperlidhjet diku tjetër, hiperlidhjet e renditjes së faqes dhe dosja mëmë e saj lihen jashtë. Koha
dhe madhësia janë ato që tregon faqja. Shumë servera e rrumbullakojnë madhësinë (`12K`), prandaj madhësitë në panel
mund të jenë të përafërta; madhësia që përdoret gjatë shfaqjes ose kopjimit është ajo e saktë e serverit.

`F3` lexon një skedar të madh copë pas cope kur serveri e lejon, kështu që një skedar i madh hapet menjëherë.
Përndryshe skedari merret i tëri më parë. Asgjë nuk mund të shkruhet: kopjimi në panel, fshirja, riemërtimi dhe
krijimi i dosjeve janë të çaktivizuara (gri).

## Fjalëkalimet

Një server që kërkon fjalëkalim ka nevojë për një emër përdoruesi në adresë: `https://ann@files.example.org/private/`.
Navigator pastaj kërkon fjalëkalimin, dhe *Ruaje në mbajtësen e çelësave* e ruan atë në mbajtësen e çelësave të
desktopit. Ai i dërgohet vetëm atij serveri dhe nuk i kalohet vendit ku serveri ridrejton.

Për çdo gjë që kërkon fjalëkalim, parapëlqeni adresat `https://`: përmes `http://` fjalëkalimi udhëton i
paenkriptuar.
