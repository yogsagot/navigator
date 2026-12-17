# Kontejnerët dhe Android

Shtojca Containers and Android hap në një panel skedarët brenda një kontejneri Docker ose Podman që po punon, ose në
një telefon apo tablet Android: mund t'i shfletoni, t'i shfaqni dhe t'i redaktoni, dhe me `F5` të kopjoni skedarë
brenda e jashtë. Ajo hap edhe një guaskë atje. Çdo hap nis një komandë: `docker exec`, `podman exec` ose `adb shell`,
ndaj komanda duhet të jetë e instaluar. Një zë, komanda e të cilit mungon, është gri, dhe këshilla e tij tregon çfarë
të instaloni.

## Hapja e një kontejneri ose një pajisjeje

`Mjetet > Lidhje > Kontejner Docker...`, *Kontejner Podman...* ose *Pajisje Android (adb)...* (edhe nën *Lidhja* në
listën `Alt+F1`/`Alt+F2`) hap një menaxher lidhjesh si ai i protokolleve të tjera. Poshtë lidhjeve tuaja të ruajtura
ai liston çfarë ka tani: kontejnerët që po punojnë me imazhet e tyre, ose pajisjet e lidhura me modelet e tyre.
Zgjidhni njërin dhe shtypni *Lidhu*. `Ctrl+R` e lexon listën përsëri, dhe *E re* e mban të zgjedhurin si lidhje të
ruajtur.

| Rreshti | Çfarë është |
|---|---|
| *Kontejneri* | Emri ose ID-ja e kontejnerit |
| *Përdoruesi* | Si kush të punohet brenda kontejnerit (`exec -u`). Bosh do të thotë përdoruesi i vetë kontejnerit |
| *Nr. serial* | Numri serial i pajisjes, siç e liston `adb devices`. Një pajisje në rrjet ka edhe portën e saj |
| *Dosja* | Ku nis paneli. Bosh do të thotë dosja e punës e kontejnerit, ose `/sdcard` në një pajisje |

Nga rreshti i komandave: `nav docker://web/srv`, `nav podman://box/` ose `nav adb://R58M123ABC/sdcard/DCIM`.

Një pajisje duhet ta ketë të aktivizuar korrigjimin me USB dhe ta ketë lejuar për këtë kompjuter. Një pajisje që nuk
e ka lejuar ende listohet si *unauthorized*; lejojeni në pajisje dhe provoni përsëri.

## Çfarë funksionon

Shfaqja, redaktimi, kopjimi brenda e jashtë, krijimi i dosjeve, riemërtimi, fshirja, atributet dhe lidhjet
funksionojnë të gjitha, si në një server. Një kontejner ka nevojë për një guaskë (`sh`) dhe mjetet e zakonshme (`ls`,
`stat`, `cat`) që skedarët e tij të lexohen; një kontejner i ndërtuar pa to nuk mund të hapet, dhe Navigator e thotë
këtë. Një kontejner që ndalet ndërsa shfaqet e mbyll lidhjen, dhe paneli kthehet te disku.

## Një guaskë atje

`Mjetet > Guaskë e largët > Kontejner Docker...`, *Kontejner Podman...* ose *Pajisje Android (adb)...* zgjedh një vend
në të njëjtin menaxher lidhjesh dhe hap atje një guaskë në një dritare: `docker exec -it` me guaskën e hyrjes së
përdoruesit, ose `adb shell`, në dosjen e zgjedhur. Dritarja mbyllet kur guaska përfundon, dhe mbetet kur dështoi vetë
komanda, që të mund të lexoni pse.
