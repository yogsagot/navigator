# Amazon S3

Zásuvný modul S3 otevírá v panelu buckety: na Amazon S3 nebo na jakékoli službě, která mluví jeho protokolem, například
MinIO, Ceph, Cloudflare R2, Backblaze B2, Wasabi nebo DigitalOcean Spaces. Můžete je procházet, zobrazovat a upravovat
soubory a pomocí `F5` kopírovat soubory dovnitř i ven. Potřebuje balíček Pythonu `boto3`, který se nainstaluje spolu
se zásuvným modulem.

## Otevření bucketu

`Nástroje > Spojení > S3 (Amazon S3)...` (nebo *S3* pod *Spojení* v seznamu `Alt+F1`/`Alt+F2`) otevře správce spojení
jako u ostatních protokolů (stránka *Spojení* v Nápovědě), s těmito řádky:

| Řádek | Co to je |
|---|---|
| *Koncový bod* | Adresa služby. Nové spojení začíná adresou Amazonu, `s3.amazonaws.com`; funguje i regionální, například `s3.eu-west-1.amazonaws.com`. Jakákoli jiná adresa, například `minio.lan:9000`, je samostatná služba |
| *Přístupový klíč* | Kdo jste. Prázdný použije už nastavené přihlašovací údaje AWS (prostředí, `~/.aws`, roli instance); název profilu z `~/.aws` použije tento profil; cokoli jiného je ID přístupového klíče a jeho tajný klíč se vyžádá jako heslo |
| *Bucket/adresář* | Bucket a adresář v něm, kde panel začíná. Prázdný vypíše buckety |
| *Šifrovat TLS (HTTPS)* | Zaškrtnuto, služba se dosahuje přes HTTPS (`s3://`); nezaškrtnuto, přes prosté HTTP (`s3+http://`), jak tomu často bývá u MinIO na vedlejším počítači |

Tajný klíč lze při vyžádání uchovat v klíčence pracovní plochy; nikam jinam se nikdy nezapisuje.

Z příkazového řádku: `nav s3://s3.amazonaws.com/bucket/dir` nebo `nav s3+http://KEY@minio.lan:9000/bucket`.

## Co se zobrazuje

Kořen vypisuje buckety účtu. Klíč, který je vypisovat nesmí, může přesto otevřít bucket podle názvu. Uvnitř bucketu
jsou adresáře prefixy objektů až po `/`.

- Soubor se při kopírování dovnitř nahraje celý: velký se nahrává po částech, jak se čte.
- Přejmenování souboru ho zkopíruje na serveru a smaže originál. Adresář se zkopíruje a pak smaže.
- Objekty nemají oprávnění, vlastníky ani odkazy, které by šlo nastavit, a jejich čas je čas nahrání.

## Když to selže

Koncový bod, který nelze dosáhnout, spojení zavře a panel se vrátí na disk. Na chybný tajný klíč se program zeptá
znovu. Bez jakýchkoli přihlašovacích údajů Navigator vyzve k zadání přístupového klíče nebo k jeho nastavení
v `~/.aws`.
