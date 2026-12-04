# Taster og farver

## Tastebindinger

*Valg > Konfiguration > Tastebindinger* ændrer, hvilken tast der gør hvad. Tasterne er opført i afsnit, ét for
hvert sted, de virker: overalt, filhåndteringen, editoren, fremviseren, dialogbokse og så videre.

![Boksen Tastebindinger: afsnittene til venstre, et afsnits kommandoer med deres taster og knapperne til højre](shots/key-bindings.svg)

Vælg en kommando og tryk på den tast, du vil have til den.

*Gem* skriver hele sættet til en fil, og *Indlæs* læser et. Navigator leveres med fire sæt: dets standard og sæt
efter WordStar, DOS Navigator 1.51 og Emacs.

Bindingerne gemmes i `keybindings.ini` i konfigurationsmappen. Taster, der flytter markøren i lister og i tekst,
er faste.

## Farver

*Valg > Farver* ændrer farverne i det tema, der er i brug.

![Boksen Farver: gruppen Filpanel valgt, dens elementer, forgrunds- og baggrundsfarverne, attributterne og en prøve på teksten](shots/colors.svg)

- *Gruppe* og *Element* vælger, hvad der skal farves.
- *Forgrund* og *Baggrund* vælger blandt de seksten farver; linjerne ved siden af tager enhver farve, som et navn
  eller som `#rrggbb`.
- De fem felter sætter fed, svag, kursiv, understreget og omvendt. Et felt, der viser `?`, lader attributten være,
  som elementet arver den.

Skærmen følger med, mens du ændrer. *OK* beholder ændringerne for dette tema; *Annuller* sætter alt tilbage.

*Gem palet* gemmer farverne som dit eget tema, som `--theme` og *Indlæs palet* så finder. *Indlæs palet* tager
farverne fra et andet tema.

Hvis du vil bruge et andet tema, så start Navigator med `--theme NAME`; `--list-themes` nævner dem.
