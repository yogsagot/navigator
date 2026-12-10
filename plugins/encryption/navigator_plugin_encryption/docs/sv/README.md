# Kryptering

*Fil > Kodning > Kryptering* krypterar och dekrypterar filer med GnuPG (`gpg`) eller `age`. Ett program som inte är
installerat är gråtonat.

![Dialogrutan Kryptera filer: programmet, en lösenfras eller mottagarnas nycklar, och två alternativ](shots/encryption.svg)

*Kryptera* arbetar på de markerade filerna, och allt inuti en markerad katalog. Varje fil skrivs bredvid sig själv
som `NAME.gpg` eller `NAME.age`.

- *Program* är *GnuPG (gpg)* eller *age*.
- *Kryptera till* en *Lösenfras*, inskriven två gånger, eller till *Mottagarnas nycklar*. Mottagare åtskiljs med
  blanksteg: nyckel-ID:n eller fingeravtryck för gpg, nycklar eller filer med nycklar för age. *Nycklar* väljer
  bland gpg:s nycklar.
- *ASCII-armor* skriver de krypterade filerna som text; gpg ger dem namnet `NAME.asc`.
- *Ta bort original* tar bort varje fil när dess krypterade kopia har skrivits.

*Dekryptera* arbetar på de markerade krypterade filerna, eller den under markören, och skriver tillbaka var och en
bredvid sig själv under sitt namn utan ändelsen. En lösenfras efterfrågas bara när en fil behöver en, och en gång
för alla.
