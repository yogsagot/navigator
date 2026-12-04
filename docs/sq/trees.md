# Pemët e dosjeve

Një pemë shfaq dosjet, me ato brenda tyre të futura më poshtë.

| Tasti | Çfarë bën |
|---|---|
| `Up`, `Down` | Lëvizin kursorin |
| `Right` | Hap dosjen dhe hyn në të |
| `Left` | Shkon te dosja ku ndodhet |
| `+`, `-` ose `Space` | Hap ose mbyll dosjen |
| `*` | Hap çdo dosje |
| `Enter` | Zgjedh dosjen |
| `Ctrl+S` | Kërkim: shkruani fillimin e një emri; `/` vazhdon brenda dosjes së gjetur |

Një pemë shfaq dosjet e fshehura kur i shfaq edhe paneli (`Ctrl+H`).

## Pema pranë një paneli

`Ctrl+T` vendos një pemë në vendin e panelit që nuk është aktiv. Ajo ndjek panelin aktiv, dhe paneli e ndjek atë:
kur kursori ndalet mbi një dosje në pemë, paneli shfaq atë dosje. Kur *Ndrysho automatikisht dosjen* nuk është e
shënuar në faqen [Panelet e skedarëve](settings.md#panelet-e-skedarëve) të cilësimeve, e bën vetëm `Enter`.

![Pema e dosjeve në vendin e një paneli, me shtegun e dosjes dhe skedarët e numëruar poshtë saj](shots/tree-panel.svg)

## Ndryshimi i dosjes

`Alt+T` hap një pemë në një kuti, nga e cila zgjidhet dosja e panelit aktiv. *MkDir* krijon një dosje nën kursor, dhe
*Rilexo* e lexon pemën sërish.

![Kutia Zgjidh dosjen: pema në të majtë me kursorin mbi src, dhe butonat e saj në të djathtë](shots/change-directory.svg)

## Dritarja e pemës

![Dritarja Pema e dosjeve: dosjet e projektit, src e hapur dhe nën kursor, dhe poshtë numri i skedarëve në të dhe madhësia e tyre](shots/tree-window.svg)

*Disku > Pema e dosjeve* e hap pemën në një dritare më vete në desktop, që qëndron e hapur ndërsa punoni gjetkë.
`Enter` mbi një dosje dërgon aty panelin aktiv të menaxherit aktiv të skedarëve. Dritarja ka menynë e vet *Pema*, me
*Rilexo* (`Ctrl+R`), *Kërkim i shpejtë* (`Ctrl+S`) dhe *Mbyll*; `Esc` e mbyll gjithashtu.

## Madhësitë e dosjeve

*Disku > Madhësia e dosjeve* mat dosjen e panelit aktiv dhe liston atë që ka brenda sipas madhësisë, që të shihni
çfarë zë vendin.

![Dritarja Madhësia e dosjeve: madhësia e çdo elementi, pjesa e tij si shirit, dhe sa elemente përmban, më të mëdhatë të parët](shots/directory-sizes.svg)

| Tasti | Çfarë bën |
|---|---|
| `Enter`, `Right` | Hyn në një dosje |
| `Backspace`, `Left` | Del prapa |
| `Ctrl+N`, `Ctrl+S`, `Ctrl+E` | Rendit sipas emrit, madhësisë, numrit të elementeve; përsëri e kthen mbrapsht |
| `Ctrl+A` | Kalon mes madhësisë së përmbajtjes dhe vendit që zë në disk |
| `F8`, `Del` | Fshin, si në një panel |
| `Ctrl+R` | Mat sërish |
