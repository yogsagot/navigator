# Asistenti

Shtojca assistant i kërkon Claude-it, modelit të inteligjencës artificiale të Anthropic, të shpjegojë skedarë, të
shkruajë një komandë guaske për atë që përshkruani dhe të shkruajë mesazhe commit-i. Ajo dërgon diçka vetëm kur
zgjidhni një nga komandat e saj dhe, para kërkesës së parë të një seance, ju thotë çfarë dërgon.

Ju duhet një çelës API i Anthropic, nga Claude Console (`console.anthropic.com`). Vendoseni te
`Opsione > Cilësimet > Asistenti` me *Çelësi API...* ose në ndryshoren e mjedisit `ANTHROPIC_API_KEY`. Nëse mjeti i
rreshtit të komandave i Anthropic është i identifikuar (`ant auth login`), përdoret ai kur nuk është vendosur asnjë
çelës. Kërkesat faturohen në llogarinë e çelësit.

## Komandat

| Komanda | Ku | Çfarë bën |
|---|---|---|
| *Shpjego këtë skedar* | `Mjetet > Shtojcat > Asistenti`, menyja e klikimit të djathtë të një skedari (nën *Shtojcat*) | Dërgon skedarin nën kursor dhe hap shpjegimin e Claude-it në shikues: çfarë është skedari, si është ndërtuar, çfarë bie në sy |
| *Përmblidh këtë skedar* | Po aty | Thelbi i skedarit në pak fjali dhe pikat e tij kryesore |
| *Komandë nga përshkrimi...* | `Mjetet > Shtojcat > Asistenti` | Pyet çfarë duhet të bëjë komanda dhe e vendos komandën që shkruan Claude në rreshtin e komandave, me një shënim që thotë çfarë bën. **Nuk ekzekutohet**: lexojeni, ndryshojeni nëse duhet dhe shtypni vetë `Enter` |
| *Sugjero mesazh (Asistenti)...* | Dritarja e commit-it e shtojcës git, menyja `Depoja Git` | Dërgon atë që është në indeks (`git diff --cached`) dhe e vendos mesazhin që shkruan Claude në rreshtin e mesazhit. Redaktojeni para se të bëni commit |

Përgjigjet e *Shpjego* dhe *Përmblidh* janë faqe Markdown, të ruajtura në dosjen e cache-it të Navigator-it, kështu që
mund t'i hapni sërish nga `Historiku i shikimit`.

## Çfarë dërgohet

- *Shpjego* dhe *Përmblidh*: emri i skedarit dhe teksti i tij. Për një skedar më të madh se kufiri në cilësime
  (fillimisht 256 KiB) ju pyet: mund të dërgoni pjesën e tij të parë ose asgjë. Skedarët binarë nuk dërgohen.
- *Komandë nga përshkrimi*: ajo që shtypët, shtegu i dosjes së panelit aktiv, emri i guaskës suaj dhe i sistemit
  tuaj operativ. Asnjë emër skedari dhe asnjë përmbajtje skedari.
- *Sugjero mesazh*: ndryshimet në indeks, deri në të njëjtin kufi.

Kërkesa e parë e çdo seance të Navigator-it pyet para dërgimit, duke përmendur çfarë dërgohet dhe modelin. Asgjë nuk
dërgohet kur niset Navigator, kur listohet një dosje ose kur shikoni një skedar.

Kur modeli refuzon të përgjigjet, ju njoftoheni. Me Opus dhe Sonnet, kërkesa mbart rezervën nga ana e serverit të
Anthropic: nëse një model refuzon për arsye sigurie, në vend të tij përgjigjet një tjetër që zgjedh Anthropic, brenda
së njëjtës kërkesë.

## Cilësimet

`Opsione > Cilësimet > Asistenti`:

| Cilësimi | Çfarë bën |
|---|---|
| *Modeli* | Claude Opus 5.5 (më i afti, fillimisht), Sonnet 5.5 (më i shpejtë, me gjysmë çmimi) ose Haiku 5.5 (më i shpejti dhe më i liri) |
| *Përpjekja* | Sa mendohet modeli para se të përgjigjet. Fillimisht *E mesme*; *E lartë* është më e ngadaltë dhe kushton më shumë, *E ulët* është më e shpejtë |
| *Sa nga skedari dërgohet* | Kufiri në KiB mbi të cilin pyetet për një skedar |
| *Pyet para kërkesës së parë të seancës* | Kur është i çaktivizuar, nuk pyetet asgjë, përveç kur një skedar është shumë i madh |
| *Çelësi API...* | Vendos çelësin, të ruajtur në mbajtësen e çelësave të desktopit kur është zgjedhur *Ruaje në mbajtësen e çelësave*, përndryshe në `navigator.ini` si tekst i thjeshtë. Një çelës bosh e heq. Rreshti pranë tregon nga vjen çelësi në përdorim |
