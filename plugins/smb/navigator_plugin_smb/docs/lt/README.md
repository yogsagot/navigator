# SMB (Windows bendrinimas)

SMB papildinys skydelyje atveria Windows arba Samba bendrinimo failus: juos galima naršyti, peržiūrėti ir redaguoti,
o failus kopijuoti į ten ir iš ten su `F5`. Jam reikia Python paketo `smbprotocol`, kurį kartu įdiegia papildinio
diegimas.

## Bendrinimo atvėrimas

`Įrankiai > Ryšys > SMB (Windows bendrinimas)...` (arba *SMB* dalyje *Ryšys* dėžėje `Alt+F1`/`Alt+F2`) atveria ryšių
tvarkytuvę, tokią pat kaip kitų protokolų (Pagalbos puslapis *Ryšiai*). Eilutės *Bendrinimas/kat.* pirmasis vardas
yra bendrinimas, o tai, kas eina po jo, yra katalogas jame: `public/docs`. Palikus eilutę tuščią, skydelis
išvardija serverio bendrinimus.

Slaptažodžio paklausiama, kai serveris jo nori, ir jį galima laikyti darbalaukio raktinėje. Jei *Naudotojas*
paliekamas tuščias, Navigator prisijungia kaip svečias arba su jau turimu Kerberos bilietu.

Iš komandų eilutės: `nav smb://user@server/share/dir`.

## Kas veikia

Sąrašo gavimas, peržiūra, redagavimas, kopijavimas į ten ir iš ten, katalogų kūrimas, pervadinimas ir šalinimas
veikia kaip diske. Windows teisės nei rodomos, nei keičiamos.
