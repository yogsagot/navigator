# Amazon S3

Az S3 bővítmény egy panelen nyit meg bucketeket: az Amazon S3-on vagy bármely szolgáltatáson, amely a protokollját beszéli, például a MinIO, a Ceph, a Cloudflare R2, a Backblaze B2, a Wasabi vagy a DigitalOcean Spaces esetében. Böngészheti őket, megtekintheti és szerkesztheti a fájlokat, és az `F5` billentyűvel be- és kimásolhatja őket. A `boto3` Python-csomagra van szüksége, amelyet a bővítmény telepítése magával hoz.

## Bucket megnyitása

Az `Eszközök > Kapcsolat > S3 (Amazon S3)...` (vagy az `Alt+F1`/`Alt+F2` listájában a *Kapcsolat* alatti *S3*) a többi protokolléhoz hasonló kapcsolatkezelőt nyit meg (lásd a Súgó *Kapcsolatok* oldalát), ezekkel a sorokkal:

| Sor | Mi ez |
|---|---|
| *Végpont* | A szolgáltatás címe. Egy új kapcsolat az Amazonéval, az `s3.amazonaws.com` címmel indul; egy regionális, például `s3.eu-west-1.amazonaws.com` is működik. Minden más cím, például `minio.lan:9000`, önálló szolgáltatás |
| *Hozzáférési kulcs* | Hogy Ön kicsoda. Üresen a már beállított AWS-hitelesítőadatokat használja (a környezetet, a `~/.aws` könyvtárat, egy példány szerepkörét); egy `~/.aws`-profil neve azt a profilt használja; bármi más egy hozzáférésikulcs-azonosító, és a titkos kulcsát jelszóként kéri |
| *Bucket/kvt.* | A bucket és azon belül egy könyvtár, ahol a panel indul. Üresen a bucketeket listázza |
| *Titkosítás TLS-sel (HTTPS)* | Bejelölve a szolgáltatást HTTPS-en (`s3://`) éri el; bejelöletlenül sima HTTP-n (`s3+http://`), ahogy a szomszéd gépen futó MinIO gyakran elérhető |

A titkos kulcs, amikor kéri, az asztal kulcstartójában megőrizhető; máshová sosem íródik.

A parancssorból: `nav s3://s3.amazonaws.com/bucket/dir` vagy `nav s3+http://KEY@minio.lan:9000/bucket`.

## Mi látható

A gyökér a fiók bucketjeit listázza. Az a kulcs, amely nem listázhatja őket, név szerint még megnyithat egy bucketet. Egy bucketen belül a könyvtárak az objektumok előtagjai egy `/` jelig.

- Egy fájl egészben töltődik fel, amikor bemásolja: egy nagy fájl olvasás közben részekben megy fel.
- Egy fájl átnevezése a kiszolgálón másolja, majd törli az eredetit. Egy könyvtárat átmásol, majd töröl.
- Az objektumoknak nincsenek beállítható jogosultságaik, tulajdonosaik vagy hivatkozásaik, és az idejük a feltöltésük ideje.

## Ha nem sikerül

Egy el nem érhető végpont lezárja a kapcsolatot, és a panel visszatér a lemezre. Hibás titkos kulcs esetén újra kéri. Ha egyáltalán nincsenek hitelesítőadatok, a Navigator azt írja, hogy adjon meg egy hozzáférési kulcsot, vagy állítson be egyet a `~/.aws` könyvtárban.
