# Cifratura

*File > Codifica > Cifratura* cifra e decifra i file con GnuPG (`gpg`) o `age`. Un programma non installato è
disattivato.

![Il riquadro Cifra file: il programma, una passphrase o le chiavi dei destinatari, e due opzioni](shots/encryption.svg)

*Cifra* agisce sui file marcati, e su tutto ciò che si trova in una directory marcata. Ogni file viene scritto
accanto a sé come `NAME.gpg` o `NAME.age`.

- *Programma* è *GnuPG (gpg)* o *age*.
- *Cifra con* una *Passphrase*, digitata due volte, o con le *Chiavi dei destinatari*. I destinatari sono separati
  da spazi: ID o impronte delle chiavi per gpg, chiavi o file di chiavi per age. *Chiavi* sceglie tra le chiavi di
  gpg.
- *ASCII armor* scrive i file cifrati come testo; gpg li chiama `NAME.asc`.
- *Elimina originali* rimuove ogni file una volta scritta la sua copia cifrata.

*Decifra* agisce sui file cifrati marcati, o su quello sotto il cursore, e riscrive ciascuno accanto a sé con il
suo nome senza la terminazione. Una passphrase viene chiesta solo quando un file ne ha bisogno, e una volta sola
per tutti.
