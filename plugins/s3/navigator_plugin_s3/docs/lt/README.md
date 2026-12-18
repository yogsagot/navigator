# Amazon S3

S3 papildinys skydelyje atveria kibirus (buckets): Amazon S3 arba bet kurioje paslaugoje, kuri kalba jo protokolu,
pavyzdžiui, MinIO, Ceph, Cloudflare R2, Backblaze B2, Wasabi ar DigitalOcean Spaces. Juos galima naršyti, failus
peržiūrėti ir redaguoti, o failus kopijuoti į ten ir iš ten su `F5`. Reikia Python paketo `boto3`, kurį kartu
atsineša papildinio diegimas.

## Kibiro atvėrimas

`Įrankiai > Ryšys > S3 (Amazon S3)...` (arba *S3* dalyje *Ryšys* dėžėje `Alt+F1`/`Alt+F2`) atveria ryšių
tvarkytuvę, tokią pat kaip kitų protokolų (Pagalbos puslapis *Ryšiai*), su šiomis eilutėmis:

| Eilutė | Kas tai |
|---|---|
| *Galinis taškas* | Paslaugos adresas. Naujas ryšys pradedamas su Amazon adresu `s3.amazonaws.com`; tinka ir regioninis, pavyzdžiui, `s3.eu-west-1.amazonaws.com`. Bet kuris kitas adresas, pavyzdžiui, `minio.lan:9000`, yra atskira paslauga |
| *Prieigos raktas* | Kas jūs esate. Tuščias naudoja jau nustatytus AWS prisijungimo duomenis (aplinką, `~/.aws`, egzemplioriaus vaidmenį); `~/.aws` profilio vardas naudoja tą profilį; visa kita yra prieigos rakto ID, o jo slaptojo rakto paklausiama kaip slaptažodžio |
| *Kibiras/kat.* | Kibiras ir katalogas jame, kur skydelis pradeda. Tuščias išvardija kibirus |
| *Šifruoti TLS (HTTPS)* | Pažymėjus, paslauga pasiekiama per HTTPS (`s3://`); nepažymėjus, per paprastą HTTP (`s3+http://`), kaip dažnai būna su MinIO gretimame kompiuteryje |

Slaptąjį raktą, kai jo paklausiama, galima laikyti darbalaukio raktinėje; niekur kitur jis neįrašomas.

Iš komandų eilutės: `nav s3://s3.amazonaws.com/bucket/dir` arba `nav s3+http://KEY@minio.lan:9000/bucket`.

## Kas rodoma

Šaknyje išvardijami paskyros kibirai. Raktas, kuriam neleidžiama jų išvardyti, vis tiek gali atverti kibirą pagal
pavadinimą. Kibiro viduje katalogai yra objektų prefiksai iki `/`.

- Failas, kai jis įkopijuojamas, įkeliamas visas: didelis įkeliamas dalimis, kol yra skaitomas.
- Failo pervadinimas jį nukopijuoja serveryje ir pašalina originalą. Katalogas nukopijuojamas, o paskui pašalinamas.
- Objektai neturi nustatomų teisių, savininkų ar nuorodų, o jų laikas yra jų įkėlimo laikas.

## Kai nepavyksta

Nepasiekiamas galinis taškas uždaro ryšį, ir skydelis grįžta į diską. Neteisingo slaptojo rakto paklausiama dar
kartą. Kai prisijungimo duomenų visai nėra, Navigator pasiūlo nurodyti prieigos raktą arba jį nustatyti `~/.aws`.
