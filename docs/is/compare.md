# Samanburður

## Bera saman möppur

*Spjald > Bera saman möppur* ber saman skrár spjaldanna tveggja eftir nafni.

![Gluggi til að bera saman möppur: hvað á að bera saman, og hvað á að gera við skrárnar sem eru ólíkar](shots/compare-directories.svg)

- *Bera saman stærð*, *Bera saman tíma*, *Bera saman eigindi* og *Bera saman innihald* velja hvað lætur tvær skrár
  með sama nafn teljast eins. Aðeins *Bera saman innihald* les skrárnar og tekur lengri tíma.
- *Velja* merkir, í hvoru spjaldi, skrárnar sem eiga sér enga samsvörun í hinu. Að afrita merktu skrárnar yfir
  færir hina möppuna upp til dagsins.
- *Afvelja* fjarlægir merkin af þessum skrám í staðinn.
- *Gluggi, endurkvæmt* ber möppurnar saman með öllu sem í þeim er, og opnar Samstilla-gluggann.

## Samstilla

Samstilla-glugginn telur upp hverja skrá sem er aðeins öðrum megin eða er ólík, með möppu vinstra spjaldsins til
vinstri. Hver röð hefur aðgerð: afrita til hægri, afrita til vinstri, eyða eða sleppa. Glugginn leggur eina til,
og valmyndin *Samstilla* breytir henni fyrir röðina undir bendlinum eða fyrir allar raðir í einu.

![Samstilla-glugginn: þrjár skrár sem eru ólíkar, hver með áttinni sem hún yrði afrituð í, og stærðir og dagsetningar á báðum hliðum](shots/synchronize.svg)

- *Samstilla*, `F5`, framkvæmir aðgerðirnar, eftir að hafa spurt.
- *Bera saman skrár*, `Enter` eða `F3`, sýnir tvær skrár raðarinnar hlið við hlið.
- *Bera aftur saman*, `Ctrl+R`, les báðar möppurnar aftur.
- *Sýna aðeins vinstri*, *Sýna aðeins hægri*, *Sýna ólíkar* og *Sýna eins* velja hvaða raðir eru taldar upp.
- *Trjásýn*, `Ctrl+T`, telur raðirnar upp sem tré af möppum.
- *Valkostir* stilla hvernig skrár eru bornar saman, og [skráamynstur](panels.md#skráamynstur) fyrir það hvaða
  skrár er litið á.

### Valkostir

*Valkostir* í Samstilla-glugganum stilla hvað er borið saman og hvernig. *Í lagi* ber báðar möppurnar saman aftur.

- *Mynstur* velur skrárnar sem litið er á; tómt ber allt saman. Mynstur eru aðskilin með `;`. `-` fyrir framan
  mynstur sleppir skrám þess, og `/` á eftir einu nefnir möppur: `*.py;-.git/`.
- *Tímar eru eins* segir hversu nálægt hvor öðrum tveir tímar verða að vera: *Nákvæmlega, á sekúndu*, *Innan 2
  sekúndna (FAT)*, eða *Innan mínútu (FTP)*.
- *Eða nákvæmlega klukkustund á milli* tekur líka tíma sem eru klukkustund í sundur sem eins, sem breyting á
  sumartíma gerir á FAT-diski.
- *Ósamhverft: hægri afritar vinstri* leggur til að eyða því sem aðeins hægri hliðin hefur, og að afrita hverja
  skrá sem er ólík til hægri, hvor sem er nýrri.

## Bera saman skrár

*Skrá > Bera saman skrár* sýnir tvær skrár hlið við hlið með mismuninn merktan. Hún tekur tvær merktu skrárnar í
virka spjaldinu. Sé engin merkt tekur hún skrána undir bendlinum og skrána með sama nafn í hinu spjaldinu, eða,
þegar engin er með því nafni, skrána undir bendli hins spjaldsins.

![Tvær útgáfur skrár hlið við hlið, breyttu og viðbættu línurnar merktar](shots/compare-files.svg)
