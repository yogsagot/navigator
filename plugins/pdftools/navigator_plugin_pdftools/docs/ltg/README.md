# PDF reiki

PDF reiki struodoj ar panelī atlaseitajim PDF failim: atzeimātajim voi tam, iz kura ir kursors. Tī atrūnās
`Reiki > Spraudni > PDF reiki`; *Grīzt lopys* i *Izvilkt lopys* ir ari PDF faila konteksta izvieļnē (zam *Spraudni*).

Kotrs jauns fails teik nūlikts blakam originalam, tymā pošā direktorejā, i asūšs fails nikod natiek puorraksteits:
aizjimts nūsaukums daboun numeru, pīmāram, `merged (2).pdf`. Vīneigais izjāmums ir *Grīzt lopys* ar *Aizvītuot originalu*.
Fails teik īraksteits voi nu pylnai, voi nimoz, i ilga darbeiba ruoda sovu gaitu i jū var apturēt.

## Apvīnuot

`Apvīnuot...` salik atlaseitūs PDF failu (divu voi vairuok) lopys cytu piec cyta vīnā jaunā failā. Lūdzeņš jūs
uzskaita taidā kuorteibā, kaidā sekuos jūs lopys: puorvītojit failu ar *Augšup* i *Lejup* i dūdit jaunajam failam
nūsaukumu (suokumā `merged.pdf`).

## Sadaleit lopuos

Kotra atlaseituo PDF kotra lopa kliust par atseviškū failu: nu `report.pdf` rūnās `report-001.pdf`, `report-002.pdf` i
tai tuoļuok.

## Izvilkt lopys

Vaicoj, kuras lopys, i tod īroksta jūs nūruodeitajā kuorteibā jaunā failā, kurs nūsaukts piec jom: `report-p1-3,5.pdf`.
Lopys nūruoda kai drukuošonys dialogā: `1-3, 5, 8-` ir lopys nu 1. leidz 3., 5. lopa i lopys nu 8. leidz beigom; `3,1`
nūlik 3. lopu pyrma 1. lopys.

## Grīzt lopys

Vaicoj, kuras lopys (suokumā vysys) i iz kuru pusi: 90 gruodi pulksteņa virzīnā, 180 gruodi voi 90 gruodi pretī
pulksteņam. Rezultats nūnuok `report-rotated.pdf` voi, ar *Aizvītuot originalu*, puori pošam failam.

## Šifrēt i atšifrēt

`Šifrēt...` divreiz prosa paroli i īroksta `report-encrypted.pdf`, kurs, jū attaisūt, prosa itū paroli. Tys izmontoj
AES-256, ja ir instalāta Python pakotne `cryptography`; bez juos teik izmontots vuojuokais RC4, i jums par tū teik
paziņuots.

`Atšifrēt...` prosa atlaseitūs šifrātūs PDF failu paroli i īroksta `report-decrypted.pdf` bez parolis.

PDF failu, kuram vajag parolis, navar apvīnuot, sadaleit, nu juo izvilkt lopys voi jū grīzt: vyspyrms jū atšifrejit.
