# Työskentely rootina

Kun levylläsi oleva vaihe evätään oikeuksien puutteen vuoksi, Navigator voi tehdä sen uudelleen rootina. Se kysyy
salasanaasi `sudo`:n kautta tai antaa `pkexec`:n kysyä. Salasanaa ei säilytetä, mutta root-oikeudet pysyvät auki
muutaman minuutin viimeisen vaiheen jälkeen ja sulkeutuvat, kun Navigator suljetaan.

## Kysymys Rootina

Kun kopiointi, siirto, poisto, uudelleennimeäminen, hakemiston tai linkin luonti, määritteiden muuttaminen,
tallennus muokkaimessa tai tiedoston lukeminen evätään, ilmoitus tarjoaa vaihtoehtoa *Rootina*: painikkeiden *Ohita*
ja *Peruuta* viereen, kun jatkettavia tiedostoja on enemmän, kuten kopioinnissa tai poistossa, ja pelkän *Peruuta*:n
viereen muuten. Valitse se, anna salasanasi, ja vaihe tehdään uudelleen rootina -- samoin jokainen saman toiminnon
myöhempi vaihe, ilman että kysytään uudelleen.

Hakemistoon meneminen, jota et saa lukea, esittää saman kysymyksen. Kun siihen vastataan, paneeli luettelee
hakemiston rootina: sen polku näytetään muodossa `root:///polku`, ja kopiointi, poisto, katselu, muokkaus ja muu
toimivat siellä kuten muuallakin. Komennot, jotka suoritettaisiin sinuna eikä rootina, kuten *Paneeliin* ja *Näytä
kovat linkit*, ovat siellä harmaina. Ylös siirtyminen hakemistoon, jonka saat lukea, vie paneelin takaisin levylle.

## Root-oikeudet

*Työkalut > Avaa root-oikeudet* kysyy salasanan kerran ja pitää root-oikeudet auki: kunnes ne suljetaan,
hakemisto, jota et saa lukea, avautuu rootina kysymättä, ja [konsoli](console.md) suorittaa root-komentotulkkia, joka
seuraa paneelia. Kun ne ovat auki, *ROOT* näkyy valikkorivillä kellon vieressä sekä näppäinrivillä, kun valikkorivi
on piilotettu tai konsoli näkyvissä.

*Työkalut > Sulje root-oikeudet* -- sama kohta, uudelleennimettynä root-oikeuksien ollessa auki -- tai *ROOT*:n
napsauttaminen sulkee ne: paneelit, jotka selasivat rootina, palaavat levylle, ja konsoli palaa omaan
komentotulkkiisi.

Root-oikeudet sulkeutuvat myös itsestään, kun niitä ei ole käytetty vähään aikaan, ja aina, kun Navigator suljetaan.

## Asetukset

Asetusten sivulla [Järjestelmä](settings.md#järjestelmä):

- *Root-oikeudet* valitsee, miten rootiksi tullaan: *Auto* käyttää `sudo`:a, muuten `pkexec`:ä; *sudo* ja *pkexec*
  käyttävät vain sitä; *Älä tarjoa koskaan* poistaa toiminnon käytöstä. Valinnalla *Älä tarjoa koskaan* tai jos
  kumpaakaan ohjelmaa ei ole asennettu, mikään ei tarjoa vaihtoehtoa *Rootina*.
- *Root auki joutoaikana* kertoo, kuinka monta minuuttia root-oikeudet pysyvät auki viimeisen vaiheen jälkeen.
  Arvolla `0` ne sulkeutuvat heti jokaisen toiminnon päätyttyä.

Kun Navigatoria suoritetaan jo rootina, mitään ei tarjota: jokainen vaihe on rootin.
