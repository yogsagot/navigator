# Binárne súbory

Zásuvný modul binaries ukazuje, čo je spustiteľný súbor alebo knižnica. `F3` na takom súbore ho otvorí ako strom,
rovnako ako `F3` zobrazuje údaje súboru JSON: vetvu otvoríte klávesom `Enter` alebo `Right`, hľadáte klávesom `F7`,
hodnotu skopírujete klávesmi `Ctrl+Shift+C`. `Shift+F3` prepne na bajty súboru a `Alt+F3` zobrazí bajty hneď od začiatku.

Súbor sa rozpozná podľa prvých bajtov, nie podľa názvu, takže sa otvorí aj program bez prípony:

| Druh | Odkiaľ pochádza |
|---|---|
| ELF | Linux, systémy BSD a väčšina ďalších systémov Unix: programy, knižnice `.so`, objekty `.o`, moduly jadra |
| PE | Windows a EFI: `.exe`, `.dll`, `.sys`, `.efi` |
| Mach-O | macOS a iOS vrátane univerzálnych súborov s niekoľkými architektúrami |

## Čo strom obsahuje

- **Súbor**: cesta, veľkosť a druh.
- **Hlavička**: 32 alebo 64 bitov, poradie bajtov, procesor, typ (program, knižnica, objekt), vstupný bod. Pri ELF
  aj interpret programu (dynamický linker).
- **Programové hlavičky**, **Sekcie** (ELF, PE), **Zavádzacie príkazy** a **Segmenty** (Mach-O): kde sa každá časť
  nachádza v súbore a v pamäti.
- **Dynamické** (ELF): knižnice, ktoré súbor potrebuje, jeho vlastné soname a cesty na vyhľadávanie.
- **Potrebné knižnice**: každá knižnica, ktorú načítava, a kde by sa našla na tomto počítači, alebo *nenájdené*. Pri
  ELF je to presne to, čo by urobil dynamický linker: cesty na vyhľadávanie, `LD_LIBRARY_PATH`, `/etc/ld.so.cache` a
  predvolené adresáre, pričom berie iba knižnicu pre rovnaký procesor a rovnakú bitovosť. **Všetky načítané knižnice**
  sledujú aj potreby samotných knižníc, ako to robí `ldd`, bez spustenia čohokoľvek. Pri súbore pre Windows sa hľadá
  iba v jeho vlastnom adresári.
- **Symboly**, **Dynamické symboly** (ELF, Mach-O), **Importy** a **Exporty** (PE): každý názov, jeho druh a adresa,
  alebo *nedefinované*, keď ho poskytuje iná knižnica.
- **Reťazce**: úseky čitateľného textu v súbore, ako ich nájde `strings`, každý pod svojím posunom.
- **Problémy**: čo sa nepodarilo prečítať, keď je súbor poškodený alebo skrátený. Čo sa prečítať podarilo, sa aj tak
  zobrazí.

Veľký súbor sa číta pod oknom *Čítanie súboru*, ktoré `Esc` zruší. Takto sa čítajú iba súbory na disku; na inej
jednotke `F3` zobrazí bajty.

Kontextová ponuka panela (v časti *Zásuvné moduly*) má na spustiteľnom súbore alebo knižnici položku *Informácie o
binárnom súbore*, ktorá otvorí strom, aj keď je `F3` nastavené na zobrazenie bajtov.

## Nastavenia

`Možnosti > Nastavenia > Binárne súbory`:

| Nastavenie | Čo robí |
|---|---|
| *F3 otvorí informácie o spustiteľnom súbore* | Ak je vypnuté, `F3` zobrazí bajty binárneho súboru ako pri každom inom súbore; kontextová ponuka (v časti *Zásuvné moduly*) strom stále otvorí |
| *Najkratší reťazec* | Najmenší počet znakov za sebou, ktorý sa počíta ako reťazec (na začiatku 6) |
| *Max. počet reťazcov* | Najviac reťazcov, ktoré strom obsahuje (na začiatku 50000); 0 neuvedie žiadny a číta rýchlejšie |
