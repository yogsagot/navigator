# Kryptering

*Fil > Koding > Kryptering* krypterer og dekrypterer filer med GnuPG (`gpg`) eller `age`. Et program som ikke er
installert, er nedtonet.

![Boksen Krypter filer: programmet, en passfrase eller mottakernes nøkler, og to valg](shots/encryption.svg)

*Krypter* virker på de merkede filene, og alt inni en merket mappe. Hver fil skrives ved siden av seg selv som
`NAVN.gpg` eller `NAVN.age`.

- *Program* er *GnuPG (gpg)* eller *age*.
- *Krypter til* en *Passfrase*, skrevet to ganger, eller til *Mottakernes nøkler*. Mottakere skilles med mellomrom:
  nøkkel-ID-er eller fingeravtrykk for gpg, nøkler eller filer med nøkler for age. *Nøkler* velger blant gpgs nøkler.
- *ASCII-armor* skriver de krypterte filene som tekst; gpg gir dem navnet `NAVN.asc`.
- *Slett originaler* fjerner hver fil når den krypterte kopien er skrevet.

*Dekrypter* virker på de merkede krypterte filene, eller den under markøren, og skriver hver tilbake ved siden av
seg selv under navnet uten endelsen. En passfrase spørres det bare om når en fil trenger en, og én gang for alle.
