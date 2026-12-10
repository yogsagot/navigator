# Kryptering

*Fil > Kodning > Kryptering* krypterer og dekrypterer filer med GnuPG (`gpg`) eller `age`. Et program, der ikke er
installeret, er nedtonet.

![Boksen Kryptér filer: programmet, en adgangsfrase eller modtagernes nøgler og to indstillinger](shots/encryption.svg)

*Kryptér* virker på de markerede filer og alt inde i en markeret mappe. Hver fil skrives ved siden af sig selv som
`NAME.gpg` eller `NAME.age`.

- *Program* er *GnuPG (gpg)* eller *age*.
- *Kryptér til* en *Adgangsfrase*, skrevet to gange, eller til *Modtagernes nøgler*. Modtagere adskilles med
  mellemrum: nøgle-id'er eller fingeraftryk for gpg, nøgler eller filer med nøgler for age. *Nøgler...* vælger blandt
  gpg's nøgler.
- *ASCII-armor* skriver de krypterede filer som tekst; gpg kalder dem `NAME.asc`.
- *Slet originaler* fjerner hver fil, når dens krypterede kopi er skrevet.

*Dekryptér* virker på de markerede krypterede filer eller den under markøren og skriver hver tilbage ved siden af sig
selv under dens navn uden endelsen. En adgangsfrase spørges der kun om, når en fil har brug for en, og én gang for
dem alle.
