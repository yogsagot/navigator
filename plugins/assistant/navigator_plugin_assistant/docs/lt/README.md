# Asistentas

Asistento papildinys prašo Claude, Anthropic dirbtinio intelekto modelio, paaiškinti failus, parašyti apvalkalo
komandą tam, ką aprašote, ir parašyti komitų žinutes. Jis ką nors siunčia tik tada, kai pasirenkate vieną iš jo
komandų, ir prieš pirmą seanso užklausą pasako, ką siųs.

Reikia Anthropic API rakto iš Claude Console (`console.anthropic.com`). Nustatykite jį
`Parinktys > Nustatymai > Asistentas` mygtuku *API raktas...* arba aplinkos kintamajame `ANTHROPIC_API_KEY`. Jei
Anthropic komandų eilutės įrankyje esate prisijungę (`ant auth login`), jis naudojamas, kai raktas nenustatytas.
Užklausos apmokamos iš rakto paskyros.

## Komandos

| Komanda | Kur | Ką ji daro |
|---|---|---|
| *Paaiškinti šį failą* | `Įrankiai > Papildiniai > Asistentas`, failo dešiniojo spustelėjimo meniu (skyriuje *Papildiniai*) | Siunčia failą po žymekliu ir atveria Claude paaiškinimą peržiūroje: koks tai failas, kaip jis sudarytas, kas jame išsiskiria |
| *Apibendrinti šį failą* | Ten pat | Failo esmė keliais sakiniais ir pagrindiniai jo punktai |
| *Komanda pagal aprašą...* | `Įrankiai > Papildiniai > Asistentas` | Paklausia, ką komanda turi daryti, ir įrašo Claude parašytą komandą į komandų eilutę su pastaba, ką ji daro. **Ji nevykdoma**: perskaitykite ją, jei reikia, pakeiskite ir patys paspauskite `Enter` |
| *Pasiūlyti žinutę (Asistentas)...* | Git papildinio komitavimo lango meniu `Git` | Siunčia tai, kas paruošta (`git diff --cached`), ir įrašo Claude parašytą žinutę į žinutės eilutę. Prieš komituodami ją pataisykite |

Atsakymai į *Paaiškinti* ir *Apibendrinti* yra Markdown puslapiai, laikomi Navigator podėlio kataloge, todėl juos galima
vėl atverti iš `Failų peržiūros istorija`.

## Kas siunčiama

- *Paaiškinti* ir *Apibendrinti*: failo pavadinimas ir jo tekstas. Dėl failo, didesnio už nustatymuose nurodytą ribą
  (iš pradžių 256 KiB), klausiama: galite siųsti jo pirmą dalį arba nieko. Dvejetainiai failai nesiunčiami.
- *Komanda pagal aprašą*: tai, ką įvedėte, aktyvaus skydelio katalogo kelias, jūsų apvalkalo ir operacinės sistemos
  pavadinimai. Jokių failų pavadinimų ir jokio failų turinio.
- *Pasiūlyti žinutę*: paruošti pakeitimai, iki tos pačios ribos.

Pirmoji kiekvieno Navigator seanso užklausa prieš siunčiant paklausia, nurodydama, kas bus siunčiama, ir modelį.
Niekas nesiunčiama, kai Navigator paleidžiamas, kai nuskaitomas katalogo sąrašas ar kai peržiūrite failą.

Kai modelis atsisako atsakyti, jums tai pranešama. Su Opus ir Sonnet užklausoje yra Anthropic serverio pusės
atsarginis variantas: jei vienas modelis atsisako dėl saugumo priežasčių, toje pačioje užklausoje vietoj jo atsako
kitas, Anthropic pasirinktas modelis.

## Nustatymai

`Parinktys > Nustatymai > Asistentas`:

| Nustatymas | Ką jis daro |
|---|---|
| *Modelis* | Claude Opus 5.5 (pajėgiausias, iš pradžių), Sonnet 5.5 (greitesnis, perpus pigesnis) arba Haiku 5.5 (greičiausias ir pigiausias) |
| *Pastangos* | Kiek modelis galvoja prieš atsakydamas. Iš pradžių *Vidutinės*; *Aukštos* lėtesnės ir kainuoja daugiau, *Žemos* greitesnės |
| *Daugiausia siunčiama failo* | Riba KiB, kurią viršijus dėl failo klausiama |
| *Klausti prieš pirmą seanso užklausą* | Išjungus nieko neklausiama, nebent failas per didelis |
| *API raktas...* | Nustato raktą, laikomą darbalaukio raktinėje, kai pažymėta *Įrašyti į raktinę*, kitaip `navigator.ini` kaip paprastas tekstas. Tuščias raktas jį pašalina. Šalia esanti eilutė nurodo, iš kur paimtas naudojamas raktas |
