# Amazon S3

Programu-jalizi ya S3 hufungua bucket kwenye paneli: kwenye Amazon S3, au kwenye huduma yoyote inayozungumza itifaki
yake, kama MinIO, Ceph, Cloudflare R2, Backblaze B2, Wasabi au DigitalOcean Spaces. Zivinjari, onyesha na uhariri
faili, na unakili faili kuingia na kutoka kwa `F5`. Inahitaji kifurushi cha Python `boto3`, ambacho huja pamoja na
kusakinisha programu-jalizi.

## Kufungua bucket

`Vifaa > Kiungo > S3 (Amazon S3)...` (au *S3* chini ya *Kiungo* katika orodha ya `Alt+F1`/`Alt+F2`) hufungua
kidhibiti cha viungo kama cha itifaki nyingine (ukurasa wa *Miunganisho* wa Usaidizi), chenye mistari hii:

| Mstari | Ni nini |
|---|---|
| *Endpoint* | Anwani ya huduma. Kiungo kipya huanza na ya Amazon, `s3.amazonaws.com`; ya kikanda kama `s3.eu-west-1.amazonaws.com` hufanya kazi pia. Anwani nyingine yoyote, kama `minio.lan:9000`, ni huduma yake yenyewe |
| *Ufikiaji (access key)* | Wewe ni nani. Tupu hutumia vitambulisho vya AWS vilivyokwisha kuwekwa (mazingira, `~/.aws`, jukumu la instance); jina la wasifu wa `~/.aws` hutumia wasifu huo; kitu kingine chochote ni kitambulisho cha ufunguo wa ufikiaji (access key ID), na ufunguo wake wa siri huulizwa kama nenosiri |
| *Bucket/folda* | Bucket, na folda ndani yake, mahali paneli inapoanzia. Tupu huorodhesha bucket |
| *Simba fiche kwa TLS (HTTPS)* | Kikiwa kimewekwa alama, huduma hufikiwa kupitia HTTPS (`s3://`); kisipowekwa alama, kupitia HTTP ya kawaida (`s3+http://`), kama MinIO kwenye mashine iliyo jirani mara nyingi ilivyo |

Ufunguo wa siri unaweza kuhifadhiwa kwenye keyring ya eneo-kazi unapoulizwa; hauandikwi mahali pengine popote.

Kutoka kwenye mstari wa amri: `nav s3://s3.amazonaws.com/bucket/dir`, au `nav s3+http://KEY@minio.lan:9000/bucket`.

## Kinachoonyeshwa

Mzizi huorodhesha bucket za akaunti. Ufunguo usioruhusiwa kuziorodhesha bado unaweza kufungua bucket kwa jina lake.
Ndani ya bucket, folda ni viambishi awali (prefix) vya vitu hadi `/`.

- Faili hupakiwa nzima inaponakiliwa kuingia: kubwa hupanda kwa sehemu kadiri inavyosomwa.
- Kubadilisha jina la faili huinakili kwenye seva na kufuta ile ya asili. Folda hunakiliwa kisha kufutwa.
- Vitu havina ruhusa, wamiliki au viungo vya kuweka, na muda wake ni wakati vilipopakiwa.

## Inaposhindwa

Endpoint isiyoweza kufikiwa hufunga muunganisho, na paneli hurudi kwenye diski. Ufunguo wa siri usio sahihi huulizwa
tena. Bila vitambulisho vyovyote, Navigator husema utoe ufunguo wa ufikiaji au uweke mmoja katika `~/.aws`.
