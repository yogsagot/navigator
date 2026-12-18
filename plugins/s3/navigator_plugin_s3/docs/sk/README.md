# Amazon S3

Zásuvný modul S3 otvorí v paneli buckety: na Amazon S3 alebo na ľubovoľnej službe, ktorá hovorí jeho protokolom, ako
MinIO, Ceph, Cloudflare R2, Backblaze B2, Wasabi či DigitalOcean Spaces. Môžete ich prechádzať, zobrazovať a upravovať
súbory a pomocou `F5` ich kopírovať dnu aj von. Potrebuje balík Pythonu `boto3`, ktorý sa nainštaluje spolu so
zásuvným modulom.

## Otvorenie bucketu

`Nástroje > Pripojenie > S3 (Amazon S3)...` (alebo *S3* v časti *Pripojenie* zoznamu `Alt+F1`/`Alt+F2`) otvorí
správcu pripojení ako pri ostatných protokoloch (stránka *Pripojenia* v Pomocníkovi) s týmito riadkami:

| Riadok | Čo to je |
|---|---|
| *Koncový bod* | Adresa služby. Nové pripojenie začína adresou Amazonu, `s3.amazonaws.com`; funguje aj regionálna, napríklad `s3.eu-west-1.amazonaws.com`. Akákoľvek iná adresa, napríklad `minio.lan:9000`, je samostatná služba |
| *Prístupový kľúč* | Kto ste. Prázdny použije už nastavené prihlasovacie údaje AWS (prostredie, `~/.aws`, rolu inštancie); názov profilu z `~/.aws` použije tento profil; čokoľvek iné je ID prístupového kľúča a jeho tajný kľúč sa vypýta ako heslo |
| *Bucket/adr.* | Bucket a adresár v ňom, kde panel začne. Prázdne vypíše buckety |
| *Šifrovať cez TLS (HTTPS)* | Ak je zaškrtnuté, služba sa dosahuje cez HTTPS (`s3://`); ak nie, cez obyčajné HTTP (`s3+http://`), ako to často býva pri MinIO na vedľajšom počítači |

Tajný kľúč sa dá pri vypýtaní uchovať v kľúčenke pracovného prostredia; nikam inam sa nezapisuje.

Z príkazového riadka: `nav s3://s3.amazonaws.com/bucket/dir` alebo `nav s3+http://KEY@minio.lan:9000/bucket`.

## Čo sa zobrazuje

Koreň vypíše buckety účtu. Kľúč, ktorý ich nesmie vypísať, môže bucket aj tak otvoriť podľa názvu. Vnútri bucketu
sú adresáre prefixy objektov až po `/`.

- Súbor sa pri kopírovaní dnu nahrá celý: veľký ide hore po častiach, ako sa číta.
- Premenovanie súboru ho skopíruje na serveri a originál vymaže. Adresár sa skopíruje a potom vymaže.
- Objekty nemajú práva, vlastníkov ani odkazy, ktoré by sa dali nastaviť, a ich čas je čas nahratia.

## Keď niečo zlyhá

Koncový bod, ktorý nie je dosiahnuteľný, zatvorí pripojenie a panel sa vráti na disk. Nesprávny tajný kľúč sa
vypýta znova. Bez akýchkoľvek prihlasovacích údajov Navigator vyzve zadať prístupový kľúč alebo ho nastaviť v
`~/.aws`.
