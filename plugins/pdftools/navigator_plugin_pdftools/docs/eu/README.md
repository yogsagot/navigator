# PDF tresnak

PDF tresnek panelean hautatutako PDF fitxategiekin egiten dute lan: markatutakoekin, edo kurtsorearen azpian dagoenarekin. `Tresnak > Osagarriak > PDF tresnak` menuan daude; *Biratu orrialdeak* eta *Atera orrialdeak* PDF baten eskuineko klikeko menuan ere badaude (*Osagarriak* azpian).

Fitxategi berri bakoitza jatorrizkoaren ondoan doa, karpeta berean, eta lehendik dagoen fitxategirik ez da inoiz gainidazten: hartuta dagoen izen batek zenbaki bat jasotzen du, `merged (2).pdf` adibidean bezala. Salbuespen bakarra *Biratu orrialdeak* da, *Ordeztu jatorrizkoa* aukerarekin. Fitxategi bat osorik idazten da edo ez da batere idazten, eta eragiketa luze batek bere aurrerapena erakusten du eta geldiarazi daiteke.

## Batu

`Batu...` aukerak hautatutako PDFen (bi edo gehiago) orrialdeak bata bestearen atzetik jartzen ditu fitxategi berri batean. Koadroak haien orrialdeak joango diren ordenan zerrendatzen ditu: mugitu bat *Gora* eta *Behera* botoiekin, eta eman izen bat fitxategi berriari (hasieran `merged.pdf`).

## Zatitu orrialdetan

Hautatutako PDF bakoitzaren orrialde bakoitza fitxategi bereizi bihurtzen da: `report.pdf` fitxategitik `report-001.pdf`, `report-002.pdf` eta abar ateratzen dira.

## Atera orrialdeak

Zein orrialde galdetzen du, eta idatzitako ordenan idazten ditu haien araberako izena duen fitxategi berri batean: `report-p1-3,5.pdf`. Orrialdeak inprimatzeko elkarrizketa-koadro batean bezala idazten dira: `1-3, 5, 8-` 1etik 3rako orrialdeak, 5. orrialdea eta 8. orrialdetik amaierarainokoak dira; `3,1` adierazpenak 3. orrialdea 1. orrialdearen aurretik jartzen du.

## Biratu orrialdeak

Zein orrialde (hasieran guztiak) eta zein norabidetan galdetzen du: 90 gradu erlojuaren norabidean, 180 gradu, edo 90 gradu erlojuaren kontra. Emaitza `report-rotated.pdf` fitxategira doa, edo, *Ordeztu jatorrizkoa* aukerarekin, fitxategiaren beraren gainera.

## Zifratu eta deszifratu

`Zifratu...` aukerak pasahitz bat bi aldiz eskatzen du eta `report-encrypted.pdf` idazten du, irekitzean pasahitz hori eskatzen duena. AES-256 erabiltzen du `cryptography` Python paketea instalatuta dagoenean; hura gabe, RC4 ahulagoa erabiltzen da eta horren berri ematen zaizu.

`Deszifratu...` aukerak hautatutako PDF zifratuen pasahitza eskatzen du eta `report-decrypted.pdf` idazten du, pasahitzik gabe.

Pasahitza behar duen PDF bat ezin da batu, zatitu edo biratu, eta ezin zaio orrialderik atera: deszifratu lehenik.
