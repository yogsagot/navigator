# Momentinės kopijos

Momentinių kopijų papildinys rodo ankstesnes katalogo ar failo versijas iš momentinių kopijų, kurias jūsų failų sistema
jau saugo:

| Rūšis | Iš kur jos gaunamos |
|---|---|
| snapper | Btrfs momentinės kopijos, kurias daro snapper (openSUSE, Fedora ir kitose), su jų datomis ir aprašais |
| Timeshift | Timeshift momentinės kopijos, Btrfs režimu ir rsync režimu (taip pat kitame diske) |
| ZFS | ZFS duomenų rinkinio momentinės kopijos |
| `.snapshot` | Momentinės kopijos, kurias NetApp ar kitas failų serveris pateikia per NFS arba SMB |

Niekas nekeičiama: momentinės kopijos tik skaitomos, o ką nors atgauti – tai įprastas kopijavimas.

## Ankstesnės versijos

`Diskas > Papildiniai > Ankstesnės versijos...` išvardija momentines kopijas, kuriose yra aktyviojo skydelio katalogas,
naujausias pirmiau, su data, rūšimi, pavadinimu ir aprašu. Prie momentinės kopijos, padarytos prieš atsirandant katalogui,
parašyta *(tada nebuvo)*. Pasirinkite vieną: aktyvusis skydelis pereina į katalogą tokį, koks jis buvo toje momentinėje
kopijoje, o kitas skydelis – į katalogą tokį, koks jis yra dabar. Norėdami atkurti failą, nukopijuokite jį į kitą pusę
klavišu `F5`.

Kai skydelis jau yra momentinės kopijos viduje, sąrašas prasideda eilute *Dabartinė versija*, kuri grąžina jį į katalogą
tokį, koks jis yra dabar.

## Lyginti su momentine kopija

`Diskas > Papildiniai > Lyginti su momentine kopija...` taip pat paprašo pasirinkti momentinę kopiją, išdėsto skydelius
greta ir atveria langą *Sinchronizavimas*: kiekvieną failą, kuris skiriasi momentinėje kopijoje ir dabar, per abu medžius
iki galo. Jo `F5` nukopijuoja pasirinktą pusę į kitą, kaip `Katalogų palyginimas`.

## Failo versijos

*Šio failo versijos* failo kontekstiniame meniu (skyriuje *Papildiniai*) išvardija to failo kopiją kiekvienoje
momentinėje kopijoje, kurioje ji yra, naujausias pirmiau. Pagal dydžius ir datas matyti, kurios skiriasi. `F3` peržiūri
vieną, `F5` nukopijuoja ją atgal, o `..` grąžina į katalogą.

## Kai nieko nerandama

- Katalogas yra failų sistemoje be momentinių kopijų (ext4, XFS be LVM momentinių kopijų): nėra ką rodyti.
- Momentinės kopijos priklauso root. openSUSE sistemoje `/.snapshots` gali skaityti tik root, ir papildinys taip ir
  pasako, užuot nieko neradęs. Paleiskite Navigator kaip root arba leiskite savo naudotojui skaityti momentines
  kopijas, kad jas matytumėte.
- ZFS momentinės kopijos išvardijamos pagal pavadinimą jų neatveriant, todėl momentinė kopija, padaryta prieš
  atsirandant katalogui, išaiškėja tik tada, kai ją atveriate.
