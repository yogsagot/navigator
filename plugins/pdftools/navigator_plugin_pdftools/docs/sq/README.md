# Mjetet PDF

Mjetet PDF punojnë me skedarët PDF të zgjedhur në panel: të shënuarit, ose atë nën kursor. Ato gjenden te
`Mjetet > Shtojcat > Mjetet PDF`; *Rrotullo faqet* dhe *Nxirr faqet* janë edhe në menynë e klikimit të djathtë të një
PDF-je (nën *Shtojcat*).

Çdo skedar i ri vendoset pranë origjinalit, në të njëjtën dosje, dhe një skedar ekzistues nuk mbishkruhet kurrë: një
emër i zënë merr një numër, si te `merged (2).pdf`. I vetmi përjashtim është *Rrotullo faqet* me
*Zëvendëso origjinalin*. Një skedar shkruhet i plotë ose aspak, dhe një veprim i gjatë tregon ecurinë e vet dhe mund të ndalet.

## Bashko

`Bashko...` vendos faqet e PDF-ve të zgjedhura (dy ose më shumë) njëra pas tjetrës në një skedar të ri. Kutia i
rendit sipas radhës në të cilën do të pasojnë faqet e tyre: lëvizni një skedar me *Lart* dhe *Poshtë*, dhe jepini
skedarit të ri një emër (`merged.pdf` në fillim).

## Ndaj në faqe

Çdo faqe e secilës PDF të zgjedhur bëhet skedar më vete: `report.pdf` jep `report-001.pdf`, `report-002.pdf` e
kështu me radhë.

## Nxirr faqet

Pyet cilat faqe, pastaj i shkruan, sipas radhës së dhënë, në një skedar të ri të emërtuar sipas tyre:
`report-p1-3,5.pdf`. Faqet shkruhen si në një dritare printimi: `1-3, 5, 8-` janë faqet 1 deri në 3, faqja 5 dhe faqet
nga 8 deri në fund; `3,1` vendos faqen 3 para faqes 1.

## Rrotullo faqet

Pyet cilat faqe (të gjitha në fillim) dhe në cilin drejtim: 90 gradë në drejtim orar, 180 gradë, ose 90 gradë kundër
orarit. Rezultati shkon te `report-rotated.pdf`, ose, me *Zëvendëso origjinalin*, mbi vetë skedarin.

## Enkripto dhe dekripto

`Enkripto...` kërkon një fjalëkalim dy herë dhe shkruan `report-encrypted.pdf`, i cili e kërkon atë fjalëkalim kur
hapet. Përdor AES-256 kur është e instaluar paketa Python `cryptography`; pa të, përdoret RC4 më i dobët dhe ju
njoftoheni për këtë.

`Dekripto...` kërkon fjalëkalimin e PDF-ve të enkriptuara të zgjedhura dhe shkruan `report-decrypted.pdf` pa
fjalëkalim.

Një PDF që kërkon fjalëkalim nuk mund të bashkohet, ndahet, të nxirren faqe prej saj ose të rrotullohet: dekriptojeni
më parë.
