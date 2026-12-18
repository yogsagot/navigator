# Amazon S3

Pêveka S3 setilan (bucket) di panelekê de vedike: li ser Amazon S3, an li ser her xizmeteke ku bi protokola wê
diaxive, wekî MinIO, Ceph, Cloudflare R2, Backblaze B2, Wasabi an DigitalOcean Spaces. Tu dikarî li wan bigerî,
pelan bibînî û biguherînî, û bi `F5` pelan bikişînî hundir û derxî. Pakêta Python a `boto3` jê re lazim e, ku
sazkirina pêvekê bi xwe re tîne.

## Vekirina setilekê

`Amûr > Girêdan > S3 (Amazon S3)...` (an *S3* di beşa *Girêdan* a qutiya `Alt+F1`/`Alt+F2` de) rêvebirê girêdanan
wekî yê protokolên din vedike (rûpela *Girêdan* a Alîkariyê), bi van rêzan:

| Rêz | Çi ye |
|---|---|
| *Xala dawî* | Navnîşana xizmetê. Girêdaneke nû bi ya Amazonê, `s3.amazonaws.com`, dest pê dike; navnîşaneke herêmî wekî `s3.eu-west-1.amazonaws.com` jî dixebite. Her navnîşaneke din, wekî `minio.lan:9000`, xizmeteke serbixwe ye |
| *Kilîta gihîştinê* | Tu kî yî. Vala, nasnameyên AWS ên ku berê hatine sazkirin bi kar tîne (jîngeh, `~/.aws`, rola mînakekê); navê profîleke `~/.aws` wê profîlê bi kar tîne; her tiştê din ID ya kilîta gihîştinê ye, û kilîta wê ya veşartî wekî şîfreyê tê pirsîn |
| *Setil/peldank* | Setil, û peldankek di hundirê wê de, ku panel lê dest pê dike. Vala, setilan lîste dike |
| *Bi TLS şîfre bike (HTTPS)* | Dema nîşankirî be, xizmet bi HTTPS tê gihîştin (`s3://`); dema nenîşankirî be, bi HTTP ya sade (`s3+http://`), wekî ku MinIO li ser makîneya cîran gelek caran e |

Dema kilîta veşartî tê pirsîn, dikare di kilîtdanka sermaseyê de were hilanîn; ew li tu cihekî din nayê nivîsandin.

Ji rêza fermanê: `nav s3://s3.amazonaws.com/bucket/dir`, an `nav s3+http://KEY@minio.lan:9000/bucket`.

## Çi tê nîşandan

Kok setilên hesabê lîste dike. Kilîteke ku destûra lîstekirina wan tune be dîsa jî dikare setilekê bi navê wê veke.
Di hundirê setilekê de, peldank pêşgirên objeyan in heta `/`.

- Dema pelek tê kopîkirin hundir, bi tevahî tê barkirin: yekî mezin, çawa tê xwendin, beş bi beş diçe jor.
- Navguhertina pelekê wê li ser pêşkêşkarê kopî dike û ya resen jê dibe. Peldankek tê kopîkirin û paşê tê jêbirin.
- Objeyan ne destûr, ne xwedî û ne girêdan hene ku werin sazkirin, û dema wan dema barkirina wan e.

## Dema têk diçe

Xaleke dawî ya ku nayê gihîştin girêdanê digire, û panel vedigere dîskê. Kilîteke veşartî ya şaş dîsa tê pirsîn.
Bêyî tu nasnameyan, Navigator dibêje ku kilîteke gihîştinê bide an yekê di `~/.aws` de saz bike.
