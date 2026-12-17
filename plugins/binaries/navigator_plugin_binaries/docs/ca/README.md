# Binaris

El connector binaries mostra què és un executable o una biblioteca. `F3` sobre un d'aquests fitxers l'obre com a arbre,
de la mateixa manera que `F3` mostra les dades d'un fitxer JSON: obriu una branca amb `Enter` o `Right`, cerqueu amb
`F7`, copieu un valor amb `Ctrl+Shift+C`. `Shift+F3` passa als bytes del fitxer, i `Alt+F3` mostra els bytes des del
principi.

Un fitxer es reconeix pels seus primers bytes, no pel seu nom, de manera que també s'obre un programa sense extensió:

| Tipus | D'on prové |
|---|---|
| ELF | Linux, els BSD i la majoria dels altres sistemes Unix: programes, biblioteques `.so`, objectes `.o`, mòduls del nucli |
| PE | Windows i EFI: `.exe`, `.dll`, `.sys`, `.efi` |
| Mach-O | macOS i iOS, inclosos els fitxers universals que contenen diverses arquitectures |

## Què conté l'arbre

- **Fitxer**: el camí, la mida i el tipus.
- **Capçalera**: 32 o 64 bits, l'ordre dels bytes, el processador, el tipus (programa, biblioteca, objecte), el punt
  d'entrada. Per a ELF, també l'intèrpret del programa (l'enllaçador dinàmic).
- **Capçaleres de programa**, **Seccions** (ELF, PE), **Ordres de càrrega** i **Segments** (Mach-O): on és cada part
  dins del fitxer i a la memòria.
- **Dinàmica** (ELF): les biblioteques que necessita, el seu propi soname i els seus camins d'execució.
- **Biblioteques necessàries**: cada biblioteca que carrega, i on es trobaria en aquest ordinador, o *no trobada*. Per a
  ELF és el que faria l'enllaçador dinàmic: els camins d'execució, `LD_LIBRARY_PATH`, `/etc/ld.so.cache` i els
  directoris per defecte, i només s'agafa una biblioteca del mateix processador i de la mateixa mida. **Totes les
  biblioteques carregades** segueix també el que necessiten les mateixes biblioteques, com fa `ldd`, sense executar
  res. Per a un fitxer de Windows només es busca al seu propi directori.
- **Símbols**, **Símbols dinàmics** (ELF, Mach-O), **Importacions** i **Exportacions** (PE): cada nom, el seu tipus i la
  seva adreça, o *no definit* quan el proporciona una altra biblioteca.
- **Cadenes**: les seqüències de text llegible del fitxer, tal com les troba `strings`, cadascuna sota el seu
  desplaçament.
- **Problemes**: el que no s'ha pogut llegir, quan el fitxer és malmès o està tallat. El que s'ha pogut llegir es mostra
  igualment.

Un fitxer gran es llegeix sota un quadre de diàleg *S'està llegint el fitxer*, que `Esc` cancel·la. Només es llegeixen
així els fitxers del disc; en una altra unitat `F3` mostra els bytes.

El menú contextual d'un plafó té (sota *Connectors*) *Informació binària* sobre un fitxer executable o una biblioteca,
que obre l'arbre fins i tot quan `F3` està configurat per mostrar els bytes.

## Configuració

`Opcions > Configuració general > Binaris`:

| Opció | Què fa |
|---|---|
| *F3 obre la informació d'un executable* | Desactivada, `F3` mostra els bytes d'un binari com ho fa amb qualsevol fitxer; el menú contextual (sota *Connectors*) continua obrint l'arbre |
| *Cadena més curta* | El nombre mínim de caràcters seguits que compten com a cadena (6 d'entrada) |
| *Màxim de cadenes llistades* | El nombre màxim de cadenes que conté l'arbre (50000 d'entrada); 0 no en llista cap i llegeix més de pressa |
