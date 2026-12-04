# Taster og farger

## Tastebindinger

*Alternativer > Konfigurasjon > Tastebindinger* endrer hvilken tast som gjør hva. Tastene er listet i deler, én for hvert
sted de virker på: overalt, filbehandleren, redigereren, visningen, dialogbokser og så videre.

![Tastebindinger-boksen: delene til venstre, kommandoene i én av dem med tastene sine, og knappene til høyre](shots/key-bindings.svg)

Velg en kommando og trykk tasten du vil ha til den.

*Lagre* skriver hele settet til en fil, og *Last inn* leser et. Navigator kommer med fire sett: sitt eget standardsett,
og sett etter WordStar, DOS Navigator 1.51 og Emacs.

Bindingene lagres i `keybindings.ini` i konfigurasjonsmappen. Tastene som flytter markøren i lister og i tekst, er
faste.

## Farger

*Alternativer > Farger* endrer fargene i temaet som er i bruk.

![Farger-boksen: gruppen Filpanel valgt, elementene i den, forgrunns- og bakgrunnsfargene, attributtene og et eksempel på teksten](shots/colors.svg)

- *Gruppe* og *Element* velger hva som skal farges.
- *Forgrunn* og *Bakgrunn* velger blant de seksten fargene; linjene ved siden av tar hvilken som helst farge, som
  navn eller som `#rrggbb`.
- De fem boksene setter fet, dempet, kursiv, understreket og omvendt. En boks som viser `?`, lar attributtet være
  slik elementet arver det.

Skjermen følger med mens du endrer. *OK* beholder endringene for dette temaet; *Avbryt* setter alt tilbake.

*Lagre palett* lagrer fargene som et tema du eier selv, som `--theme` og *Last inn palett* da finner. *Last inn
palett* henter fargene fra et annet tema.

Hvis du vil bruke et annet tema, starter du Navigator med `--theme NAVN`; `--list-themes` navngir dem.
