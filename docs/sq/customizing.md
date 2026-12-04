# Tastet dhe ngjyrat

## Tastet e shkurtra

*Opsione > Konfigurimi > Tastet e shkurtra* ndryshon cili tast çfarë bën. Tastet listohen në seksione, një për çdo
vend ku veprojnë: kudo, menaxheri i skedarëve, redaktuesi, shikuesi, kutitë e dialogut e kështu me radhë.

![Kutia Tastet e shkurtra: seksionet në të majtë, komandat e njërit me tastet e tyre, dhe butonat në të djathtë](shots/key-bindings.svg)

Zgjidhni një komandë dhe shtypni tastin që e doni për të.

*Ruaj* shkruan të gjithë bashkësinë në një skedar, dhe *Ngarko* e lexon një. Navigator vjen me katër bashkësi:
atë të parazgjedhur, dhe bashkësi sipas WordStar, DOS Navigator 1.51 dhe Emacs.

Tastet e shkurtra ruhen në `keybindings.ini` në dosjen e konfigurimit. Tastet që lëvizin kursorin në lista dhe në
tekst janë fikse.

## Ngjyrat

*Opsione > Ngjyrat* ndryshon ngjyrat e temës në përdorim.

![Kutia Ngjyrat: grupi Paneli i skedarëve i zgjedhur, elementet e tij, ngjyrat e planit të parë dhe të sfondit, atributet dhe një shembull teksti](shots/colors.svg)

- *Grupi* dhe *Elem.* zgjedhin çfarë ngjyroset.
- *Plani i parë* dhe *Sfondi* zgjedhin nga gjashtëmbëdhjetë ngjyrat; rreshtat pranë tyre pranojnë çdo ngjyrë, si
  emër ose si `#rrggbb`.
- Pesë kutitë caktojnë të trashë, të zbehtë, të pjerrët, të nënvizuar dhe të kundërt. Një kuti që tregon `?` e lë
  atributin siç e trashëgon elementi.

Ekrani ndjek ndërsa ndryshoni gjëra. *OK* i mban ndryshimet për këtë temë; *Anulo* kthen gjithçka.

*Ruaj paletën* i ruan ngjyrat si një temë tuajën, që `--theme` dhe *Ngarko paletën* e gjejnë pastaj. *Ngarko
paletën* merr ngjyrat e një teme tjetër.

Për të përdorur një temë tjetër, nisni Navigator me `--theme EMRI`; `--list-themes` i emërton ato.
