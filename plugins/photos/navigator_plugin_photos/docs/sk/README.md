# Fotky

Zásuvný modul photos zobrazuje v paneloch, čo hovorí EXIF obrázka, premenúva obrázky podľa toho, kedy boli
odfotené, a upravuje veľa obrázkov naraz. Potrebuje Pillow, knižnicu Pythonu na prácu s obrázkami
(`pip install Pillow`); bez nej sú príkazy sivé a povedia prečo.

## V paneloch

Okno *Nastavenie stĺpcov* (`Alt+K`) má pre podrobné zobrazenie tri stĺpce, na začiatku vypnuté:

| Stĺpec | Čo zobrazuje |
|---|---|
| *Odfotené* | Kedy bol obrázok odfotený, ako to zaznamenal fotoaparát |
| *Fotoaparát* | Výrobcu a model fotoaparátu |
| *Pixely* | Jeho šírku a výšku tak, ako ho vidno (obrázok, ktorý fotoaparát zaznamenal ako otočený, sa zobrazí otočený) |

`Alt+B` (poradie triedenia) obsahuje *podľa dátumu vytvorenia*: obrázky od najstaršieho, potom súbory, ktoré
nehovoria, kedy boli odfotené.

Obrázky sa čítajú len vtedy, keď je zobrazený niektorý z týchto stĺpcov alebo je panel zoradený podľa dátumu
vytvorenia, takže adresár, kde ich nepoužívate, nestojí nič. Čítajú sa obrázky JPEG, TIFF, PNG, WebP a (so zásuvnými
modulmi Pillow pre ne) HEIC a AVIF.

## Premenovať podľa dátumu vytvorenia

Označte obrázky a zvoľte `Nástroje > Zásuvné moduly > Fotky (EXIF) > Premenovať podľa dátumu vytvorenia...` alebo tú
istú položku v kontextovej ponuke obrázka (pod *Zásuvné moduly*). Otvorí sa okno hromadného premenovania (`Alt+A`),
v ktorom je časom každého obrázka dátum, keď bol odfotený, a maska názvu je `[Y]-[M]-[D]_[h][m][s]`, takže z
`IMG_4021.jpg` sa stane `2026-07-14_183302.jpg`. Všetko, čo okno vie, je k dispozícii: zmeňte masku
(`[Y][M][D]_[C:3]`, `[N]_[Y]`...), pozrite si každý nový názov skôr, než sa čokoľvek premenuje, a vráťte premenovanie
pomocou `Ctrl+Z`. Obrázok, ktorý nehovorí, kedy bol odfotený, použije čas svojho súboru.

Maska, s ktorou ste tu začali, sa nezachová ako vlastná maska okna: ďalšie `Alt+A` začne tým, čo ste tam použili
naposledy.

## Upraviť obrázky

Označte obrázky a zvoľte `Nástroje > Zásuvné moduly > Fotky (EXIF) > Upraviť obrázky...`:

| Voľba | Čo robí |
|---|---|
| *Narovnať* | Otočí každý obrázok tak, ako ho podľa záznamu fotoaparátu držali, aby sa všade zobrazoval správne |
| *Zmenšiť* | Zmenší obrázok, ktorého dlhšia strana má viac pixelov, než je zadané číslo; menší ostane, ako je |
| *Odstrániť metadáta* | Vynechá EXIF (fotoaparát, nastavenia, miesto, kde bol odfotený) a farebný profil. Urobte to pred zdieľaním obrázkov |
| *Zachovať časy súborov* | Nové súbory si ponechajú časy zmeny originálov |
| *Formát súboru* | Uloží ako JPEG, PNG, WebP alebo TIFF, alebo každý v jeho vlastnom formáte |
| *Kvalita* | Pre JPEG a WebP: 95 sa od originálu sotva odlíši, nižšia je menšia |
| *Zapísať* | Cez originály, alebo ako nové súbory, ktorých názvy majú pridanú príponu (`photo_edited.jpg`) |

Opätovné uloženie JPEG zakaždým trochu zníži kvalitu, nech je zvolené čokoľvek. Prevod do iného formátu zapíše nový
súbor (`photo.png`) a originál ponechá. Každý obrázok sa zapíše celý alebo vôbec: ten, ktorý zlyhá, je uvedený na
konci a ostatné sa dokončia.
