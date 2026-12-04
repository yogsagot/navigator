# Klavišai ir spalvos

## Klavišų priskyrimai

*Parinktys > Konfigūracija > Klavišų priskyrimai* keičia, kuris klavišas ką daro. Klavišai išvardyti skiltimis,
po vieną kiekvienai vietai, kurioje jie veikia: visur, failų tvarkytuvėje, redaktoriuje, peržiūroje, dialogo
languose ir t. t.

![Dėžė Klavišų priskyrimai: kairėje skiltys, vienos jų komandos su klavišais, dešinėje mygtukai](shots/key-bindings.svg)

Pasirinkite komandą ir paspauskite jai norimą klavišą.

*Įrašyti* įrašo visą rinkinį į failą, o *Įkelti* jį nuskaito. Navigator pateikiamas su keturiais rinkiniais: savo
numatytuoju ir rinkiniais pagal WordStar, DOS Navigator 1.51 ir Emacs.

Priskyrimai laikomi `keybindings.ini` konfigūracijos kataloge. Klavišai, judinantys žymeklį sąrašuose ir tekste,
yra nekeičiami.

## Spalvos

*Parinktys > Spalvos* keičia naudojamos temos spalvas.

![Dėžė Spalvos: pasirinkta grupė File Panel, jos dalys, priekinė ir fono spalvos, atributai ir teksto pavyzdys](shots/colors.svg)

- *Grupė* ir *Dalis* parenka, ką spalvinti.
- *Priekinė* ir *Fonas* renkasi iš šešiolikos spalvų; šalia esančios eilutės priima bet kokią spalvą, vardu arba
  kaip `#rrggbb`.
- Penki langeliai nustato pastorintą, blankų, kursyvą, pabraukimą ir apverstą. Langelis su `?` palieka atributą
  tokį, kokį dalis paveldi.

Ekranas keičiasi jums keičiant. *OK* išsaugo pakeitimus šiai temai; *Atšaukti* viską grąžina.

*Įrašyti paletę* išsaugo spalvas kaip jūsų pačių temą, kurią randa `--theme` ir *Įkelti paletę*. *Įkelti paletę*
paima kitos temos spalvas.

Kad naudotumėte kitą temą, paleiskite Navigator su `--theme NAME`; `--list-themes` išvardija jas.
