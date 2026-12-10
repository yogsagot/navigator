# Šifrování

*Soubor > Kódování > Šifrování* šifruje a dešifruje soubory pomocí GnuPG (`gpg`) nebo `age`. Program, který není
nainstalován, je zašedlý.

![Dialogové okno Šifrovat soubory: program, heslo nebo klíče adresátů a dvě volby](shots/encryption.svg)

*Zašifrovat* pracuje s označenými soubory a se vším uvnitř označeného adresáře. Každý soubor se zapíše vedle sebe
jako `NAME.gpg` nebo `NAME.age`.

- *Program* je *GnuPG (gpg)* nebo *age*.
- *Šifrovat pro*: *Heslo*, zadané dvakrát, nebo *Klíče adresátů*. Adresáti se oddělují mezerami: ID klíčů nebo
  otisky pro gpg, klíče nebo soubory s klíči pro age. Tlačítko *Klíče* vybírá z klíčů gpg.
- *ASCII obal* zapíše zašifrované soubory jako text; gpg je pojmenuje `NAME.asc`.
- *Odstranit zdrojové* odstraní každý soubor, jakmile je zapsána jeho zašifrovaná kopie.

*Dešifrovat* pracuje s označenými zašifrovanými soubory, nebo se souborem pod kurzorem, a každý zapíše zpět vedle
sebe pod jeho názvem bez koncovky. Na heslo se ptá, jen když je soubor potřebuje, a jednou pro všechny.
