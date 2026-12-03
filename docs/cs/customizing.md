# Klávesy a barvy

## Klávesové zkratky

*Volby > Konfigurace > Klávesové zkratky* mění, která klávesa co dělá. Klávesy jsou vypsány v oddílech, jeden pro
každé místo, kde fungují: všude, ve správci souborů, v editoru, v prohlížeči, v dialogových oknech a tak dále.

![Dialogové okno Klávesové zkratky: vlevo oddíly, příkazy jednoho z nich s jejich klávesami a vpravo tlačítka](shots/key-bindings.svg)

Vyberte příkaz a stiskněte klávesu, kterou pro něj chcete.

*Uložit* zapíše celou sadu do souboru a *Načíst* ji ze souboru přečte. Navigator obsahuje čtyři sady: svou
výchozí a sady podle WordStaru, DOS Navigatoru 1.51 a Emacsu.

Klávesové zkratky se ukládají do `keybindings.ini` v konfiguračním adresáři. Klávesy, které pohybují kurzorem v
seznamech a v textu, jsou pevné.

## Barvy

*Volby > Barvy* mění barvy používaného motivu.

![Dialogové okno Barvy: vybraná skupina Souborový panel, její položky, barva písma a pozadí, atributy a ukázka textu](shots/colors.svg)

- *Skupina* a *Položka* vybírají, co se obarví.
- *Písmo* a *Pozadí* vybírají ze šestnácti barev; řádky vedle nich přijmou jakoukoli barvu, jako název nebo jako
  `#rrggbb`.
- Pět polí nastavuje tučné, tlumené, kurzívu, podtržení a inverzi. Pole zobrazující `?` ponechá atribut takový,
  jaký položka zdědí.

Obrazovka se mění spolu s vašimi změnami. *OK* změny pro tento motiv ponechá; *Storno* vše vrátí.

*Uložit paletu* uloží barvy jako váš vlastní motiv, který pak najdou `--theme` a *Načíst paletu*. *Načíst paletu*
převezme barvy jiného motivu.

Chcete-li použít jiný motiv, spusťte Navigator s `--theme NAME`; `--list-themes` motivy vypíše.
