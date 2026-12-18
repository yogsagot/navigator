# Partajare web

Pluginul share trimite fișiere pe un telefon, o tabletă sau alt calculator din aceeași rețea, fără cabluri, cloud sau
aplicații: Navigator oferă fișierele pe o pagină web temporară, iar celălalt dispozitiv o deschide scanând un cod QR.

## Partajarea

Selectați fișiere (și directoare) și alegeți `Utilitare > Pluginuri > Partajare web...` sau *Partajare în rețea...*
din meniul de clic dreapta (sub *Pluginuri*). Se deschide o fereastră cu:

- un cod QR: scanați-l cu camera telefonului pentru a deschide pagina;
- adresa, de tastat în browserul altui calculator (*Copiere adresă* o pune în clipboard);
- de câte ori s-a descărcat ceva, în titlu și lângă adresă.

Pagina enumeră ce se partajează: fiecare fișier de descărcat, fiecare director ca zip al conținutului său și, când
sunt mai multe, totul împreună ca un singur zip. Închideți fereastra sau apăsați *Oprire* pentru a încheia
partajarea; ea se încheie și când Navigator se închide. Puteți lucra mai departe în Navigator cât timp partajează.

## Ce e bine de știut despre siguranță

- Adresa conține un cod aleatoriu. Un dispozitiv fără el – sau cu unul greșit – primește *not found* (negăsit) și
  nu i se oferă niciodată nimic altceva: doar ce ați selectat, niciodată alte fișiere de pe calculator. O legătură
  dintr-un director partajat care duce în afara lui este lăsată pe dinafară din zipul său.
- Partajarea are loc doar în rețeaua locală și durează doar cât fereastra ei este deschisă.
- Pagina este HTTP simplu, nu HTTPS: oricine din aceeași rețea vede adresa ar putea lua fișierele. Folosiți-o într-o
  rețea în care aveți încredere (acasă, nu pe Wi-Fi-ul unei cafenele).
- Un firewall de pe acest calculator poate ține celelalte dispozitive afară: permiteți portul arătat în adresă sau
  setați un port fix (mai jos) și permiteți-l pe acela.

## Primirea fișierelor

Cu `allow_upload` activat, pagina are și *Send files here* (Trimiteți fișiere aici): fișierele trimise de pe telefon
ajung în directorul panoului, cu numele lor (numerotate dacă numele e ocupat), fiecare nu mai mare decât limita.
Dezactivată la început.

## Setări

În `navigator.ini`, sub `[plugin_share]`:

| Setare | Ce face |
|---|---|
| `allow_upload` | Pagina primește fișierele trimise către ea (dezactivată la început) |
| `max_upload_mib` | Cel mai mare fișier care poate fi trimis, în MiB (2048) |
| `address` | Adresa pe care se partajează; goală: adresa acestui calculator în rețeaua locală |
| `port` | Portul; 0 (la început): oricare liber |

Codul QR are nevoie de pachetul Python `segno`; fără el fereastra arată doar adresa.
