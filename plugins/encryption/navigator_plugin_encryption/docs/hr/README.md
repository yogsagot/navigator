# Šifriranje

*Datoteka > Kodiranje > Šifriranje* šifrira i dešifrira datoteke pomoću GnuPG-a (`gpg`) ili programa `age`.
Program koji nije instaliran prikazan je sivo.

![Okvir Šifriraj datoteke: program, lozinka ili ključevi primatelja i dvije mogućnosti](shots/encryption.svg)

*Šifriraj* djeluje na označene datoteke i sve unutar označene mape. Svaka se datoteka zapisuje uz sebe kao
`NAME.gpg` ili `NAME.age`.

- *Program* je *GnuPG (gpg)* ili *age*.
- *Šifriraj za* *Lozinka*, upisanu dvaput, ili za *Ključevi primatelja*. Primatelji se odvajaju razmacima: ID-ovi
  ključeva ili otisci za gpg, ključevi ili datoteke ključeva za age. *Ključevi* bira među gpg ključevima.
- *ASCII armor* zapisuje šifrirane datoteke kao tekst; gpg ih naziva `NAME.asc`.
- *Izbriši izvornike* uklanja svaku datoteku nakon što je zapisana njezina šifrirana kopija.

*Dešifriraj* djeluje na označene šifrirane datoteke ili na onu pod pokazivačem i zapisuje svaku natrag uz sebe
pod nazivom bez nastavka. Lozinka se traži samo kada je neka datoteka treba, i to jednom za sve.
