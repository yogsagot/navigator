# Etiketat

Shtojca e etiketave ju lejon t'u vini skedarëve dhe dosjeve etiketa me fjalë tuajat («punë», «fatura», «për
t'u lexuar») dhe t'i gjeni përsëri sipas etiketës. Etiketat janë ato që përdor Dolphin i KDE-së: ruhen bashkë me çdo
skedar në atributin e tij të zgjeruar `user.xdg.tags`, kështu që një etiketë e vënë në Navigator shfaqet në Dolphin
dhe anasjelltas, dhe ato udhëtojnë me skedarin kur ai kopjohet ose zhvendoset në një disk të të njëjtit lloj.

## Shfaqja e etiketave

- Pas një emri me etiketa, në panele shfaqet një `•`.
- Kutia *Cilësimi i kolonave* (`Alt+K`) ka një kolonë *Etiketat* për pamjen e detajuar, fillimisht të fikur, që
  liston etiketat e çdo skedari.
- `Alt+B` (renditja) ka *sipas etiketave*: së pari skedarët me etiketa, të grupuar sipas etiketave të tyre, ata pa
  etiketa në fund.

## Etiketimi

Zgjidhni skedarët (ose vendosni kursorin mbi njërin) dhe zgjidhni
`Mjetet > Shtojcat > Etiketat e skedarëve > Etiketo...`, ose *Etiketat...* në menynë e klikimit të djathtë të
panelit (nën *Shtojcat*). Kutia tregon etiketat që i kanë të përbashkëta të gjithë skedarët, të ndara me presje.
Ndryshojini dhe shtypni `Enter`:

- një etiketë që shtoni i shtohet çdo skedari të zgjedhur;
- një etiketë që hiqni i hiqet çdo skedari të zgjedhur;
- etiketat e tjera të çdo skedari mbeten të paprekura.

Pastrimi i rreshtit heq etiketat e përbashkëta. Një etiketë nuk mund të përmbajë presje.

Etiketat shkruhen ashtu siç shkruhen atributet e skedarëve (`Alt+E`), prandaj një shtojcë që ruan skedarët tuaj mund
ta refuzojë, dhe aty ku nuk keni leje ofrohet *Si root*. `Skedari > Zhbëj` (`Ctrl+Z`) i kthen etiketat siç ishin.

## Gjetja sipas etiketës

`Mjetet > Shtojcat > Etiketat e skedarëve > Gjej sipas etiketës...` kërkon një etiketë dhe liston çdo skedar dhe
dosje nën dosjen e panelit që e ka atë, pa dallim shkronjash të mëdha e të vogla (`Red` gjen `red`). Lista është një
listë e skedarëve të gjetur: punoni me skedarët si në çdo panel, dhe `..` ju kthen mbrapa.

## Ku funksionojnë etiketat

Vetëm te skedarët në diskun e këtij kompjuteri, dhe vetëm aty ku sistemi i skedarëve ruan atribute të zgjeruara.
Sistemet e zakonshme të skedarëve të Linux-it i ruajnë (ext4, Btrfs, XFS, dhe tmpfs në kernelet e reja); disqet FAT
dhe exFAT jo, as disa ndarje në rrjet. Një skedar atje thjesht nuk ka etiketa. As arkivat dhe panelet e largëta nuk
kanë.
