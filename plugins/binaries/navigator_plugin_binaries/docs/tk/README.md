# Ikilik faýllar

Ikilik faýllar plagini ýerine ýetirilýän faýlyň ýa-da kitaphananyň näme bolýandygyny görkezýär. Şeýle faýlda `F3` ony agaç hökmünde açýar, edil `F3` JSON faýlynyň maglumatyny görkezişi ýaly: şahany `Enter` ýa-da `Right` bilen açyň, `F7` bilen gözläň, bahany `Ctrl+Shift+C` bilen göçüriň. `Shift+F3` faýlyň baýtlaryna geçýär, `Alt+F3` bolsa başdan baýtlary görkezýär.

Faýl adyndan däl-de, ilkinji baýtlaryndan tanalýar, şonuň üçin giňeltmesi bolmadyk programma hem açylýar:

| Görnüşi | Nireden gelýär |
|---|---|
| ELF | Linux, BSD-ler we beýleki Unix ulgamlarynyň köpüsi: programmalar, `.so` kitaphanalary, `.o` obýektleri, ýadro modullary |
| PE | Windows we EFI: `.exe`, `.dll`, `.sys`, `.efi` |
| Mach-O | macOS we iOS, birnäçe arhitekturany saklaýan uniwersal faýllar hem |

## Agaçda näme bar

- **Faýl**: ýoly, ölçegi we görnüşi.
- **Sözbaşy**: 32 ýa-da 64 bit, baýt tertibi, prosessor, görnüşi (programma, kitaphana, obýekt), giriş nokady. ELF üçin programmanyň interpretatory (dinamiki baglaýjy).
- **Programma sözbaşylary**, **Bölümler** (ELF, PE), **Ýükleme buýruklary** we **Segmentler** (Mach-O): her bölegiň faýlda we ýatda nirede ýerleşýändigi.
- **Dinamiki** (ELF): oňa gerek kitaphanalar, onuň öz soname-i we işleýiş ýollary.
- **Gerekli kitaphanalar**: ol ýükleýän her kitaphana we onuň bu kompýuterde nireden tapyljakdygy ýa-da *tapylmady*. ELF üçin bu dinamiki baglaýjynyň etjek işidir: işleýiş ýollary, `LD_LIBRARY_PATH`, `/etc/ld.so.cache` we deslapky kataloglar, diňe şol bir prosessoryň we şol bir razrýadyň kitaphanasy alynýar. **Ähli ýüklenen kitaphanalar** kitaphanalaryň öz zerurlyklaryny hem yzarlaýar, `ldd` edişi ýaly, hiç zady işletmezden. Windows faýly üçin diňe onuň öz katalogyna seredilýär.
- **Simwollar**, **Dinamiki simwollar** (ELF, Mach-O), **Importlar** we **Eksportlar** (PE): her at, onuň görnüşi we salgysy, ýa-da ony başga kitaphana berýän bolsa *kesgitlenmedik*.
- **Setirler**: faýldaky okalýan tekst yzygiderlikleri, `strings` tapyşy ýaly, her biri öz ofsetiniň astynda.
- **Meseleler**: faýl zaýalanan ýa-da kesilen bolsa, okalyp bilinmedik zatlar. Okalyp bilnen zatlar barybir görkezilýär.

Uly faýl *Faýl okalýar* penjiresiniň astynda okalýar, ony `Esc` ýatyrýar. Diňe diskdäki faýllar şeýle okalýar; başga sürüjide `F3` baýtlary görkezýär.

Paneliň sag düwme menýusynda (*Plaginler* bölüminde) ýerine ýetirilýän faýlda ýa-da kitaphanada *Ikilik maglumat* bar, ol `F3` baýtlary görkezer ýaly sazlanan ýagdaýynda hem agajy açýar.

## Sazlamalar

`Parametrler > Sazlamalar > Ikilik faýllar`:

| Sazlama | Näme edýär |
|---|---|
| *F3 ýerine ýetirilýän faýlyň maglumatyny açýar* | Öçürilen bolsa, `F3` ikilik faýlyň baýtlaryny islendik faýlyňky ýaly görkezýär; sag düwme menýusy (*Plaginler* bölüminde) barybir agajy açýar |
| *Iň gysga setir* | Setir hasaplanýan yzygider nyşanlaryň iň az sany (başda 6) |
| *Görkezilýän setirleriň iň köpüsi* | Agajyň saklaýan setirleriniň iň köp sany (başda 50000); 0 hiç birini görkezmeýär we has çalt okaýar |
