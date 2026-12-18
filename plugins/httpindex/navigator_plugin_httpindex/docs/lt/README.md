# HTTP katalogai

Papildinys „HTTP katalogai“ skydelyje atveria žiniatinklio serverio katalogo sąrašą: puslapius, kuriuos Apache, nginx,
lighttpd, Caddy ar `python -m http.server` sukuria iš katalogo, pavyzdžiui, distribucijos veidrodį, kompiliavimo
serverio atsisiuntimus ar kolegos bendrinamą aplanką. Jų failai išvardijami kaip katalogo failai. `F3` peržiūri vieną,
`F5` kopijuoja failus į kitą skydelį, o `Enter` įeina į katalogą.

## Atvėrimas

- `Įrankiai > Ryšys > HTTP katalogas...` arba *HTTP katalogas...* dalyje *Ryšys* dėžėje `Alt+F1`/`Alt+F2`: įveskite
  adresą, pavyzdžiui, `https://mirror.example.org/pub/`.
- Paleidžiant iš komandų eilutės: `nav https://mirror.example.org/pub/`.

`Alt+H` (Atsijungti) jį uždaro, kaip ir bet kurį ryšį.

## Kas rodoma

Pavadinimai imami iš puslapio nuorodų: kiekviena nuoroda į kažką tame kataloge yra įrašas, o ta, kuri baigiasi `/`,
yra katalogas. Nuorodos kitur, puslapio rikiavimo nuorodos ir jo tėvinis katalogas praleidžiami. Laikas ir dydis yra
tokie, kokius rodo puslapis. Daug serverių dydį suapvalina (`12K`), todėl skydelio dydžiai gali būti apytiksliai;
peržiūrint ar kopijuojant naudojamas tikslus serverio dydis.

`F3` didelį failą skaito dalimis, kai serveris tai leidžia, todėl didelis failas atsiveria iš karto. Kitaip failas
pirma parsiunčiamas visas. Nieko negalima įrašyti: kopijavimas į skydelį, šalinimas, pervadinimas ir katalogų kūrimas
yra papilkinti.

## Slaptažodžiai

Serveriui, kuris prašo slaptažodžio, adrese reikia naudotojo vardo: `https://ann@files.example.org/private/`. Tada
Navigator paklausia slaptažodžio, o *Įrašyti į raktinę* išsaugo jį darbalaukio raktinėje. Jis siunčiamas tik tam
serveriui ir neperduodamas ten, kur serveris peradresuoja.

Viskam, kam reikia slaptažodžio, rinkitės `https://` adresus: per `http://` slaptažodis keliauja nešifruotas.
