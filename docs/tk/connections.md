# Baglanyşyklar

Panel serwere nähili goýulýar we ulanýan baglanyşyklaryňyz nähili saklanýar. Her görnüş ýeriň näme bolýandygy we oňa ýetmegiň başga ýollary [Diskden başga ýerler](drives.md) sahypasynda.

## Baglanyşyk dolandyryjysy

*Gurallar > Baglanyşyk* ýazgylarynyň her biri, meselem *SSH (SFTP)* (`Alt+F11`), şol protokol üçin saklanan baglanyşyklary çepde we bir baglanyşygyň setirlerini sagda açýar.

![SSH baglanyşyk gutusy: çepde üç ýazylan baglanyşyk, sagda birinjisiniň ady, serweri, ulanyjysy, porty we bukjasy](shots/link-manager.svg)

- Gutu boş setirler bilen açylýar. Saklanmaýan baglanyşyk üçin olary dolduryň we *Birikmek* düwmesine basyň.
- Setirlere salmak üçin *Ýazylanlar* astyndan bir baglanyşygy saýlaň. Goşa basmak oňa birikdirýär.
- *Täze* saklanýan baglanyşyk döredýär, ady üstünden ýazyp bolýar. *Ýazmak* üýtgedeniňizi saklaýar; üýtgedilen baglanyşyk `*` bilen bellenýär, ondan çykmak ýazmalymy diýip soraýar. *Pozmak* baglanyşygy aýyrýar.
- *Birikmek* işjeň paneli şol ýere iberýär. *Gurallar > Uzak gabyk*-dan ol gabygy penjirede açýar.

Setirler [baglanyşygyň](#baglanyşyk) setirleri. Her biri öňki bahasyny ýatda saklaýar; setirde `Down` onuň taryhyny açýar.

SSH dolandyryjysynda üç sany goşmaça bar:

- *ssh param.* uzak gabyk açylanda `ssh`-a berilýär.
- *Ugrukdyrmalar* baglanyşygyň [port ugrukdyrmalaryny](#port-ugrukdyrmalary) kesgitleýär.
- *Açary göçürmek* açyk açaryňyzyň birini serwere goýýar, şeýdip soňky baglanyşyklara parol gerek bolmaýar.

rclone dolandyryjysynyň *Sazlamak* düwmesi uzak ýerleri sazlamak üçin `rclone config` işledýär.

## Baglanyşyk

![Doldurylan SSH baglanyşyk gutusy: serwer, ulanyjy, port, bukja we at, we Baglanyşyklar sanawynda saklamak](shots/connect.svg)

| Setir | Ol näme |
|---|---|
| *Serwer* | Serweriň ady ýa-da salgysy. SSH üçin `~/.ssh/config`-daky `Host` ady işleýär, we faýlyň aýdany boş goýlan ulanyjyny we porty doldurýar |
| *Ulanyjy* | Birikmeli ulanyjy |
| *Port* | Protokolyň adaty portundan başga bolsa, port |
| *Bukja* | Paneliň serwerde başlaýan ýeri |
| *Ady* | Baglanyşygyň saklanýan ady |

Setirler protokollar arasynda biraz tapawutlanýar: FTP baglanyşygynda ony FTPS edýän *TLS bilen şifrlemek* bar, GVfs/KIO ýeriniň bolsa diňe *Ady* we *URI* bar.

*Baglanyşyklar sanawynda saklamak* baglanyşygy adynyň astynda ýazýar, bir ädimde gaýtadan birikmek üçin.

## Parollar we parol sözlemleri

Serweriň paroly ýa-da hususy açaryň parol sözlemi baglanyşyga gerek bolanda soralýar. *Açarlar toplumyna ýazmak* ony iş stolunyň açarlar toplumynda ýadyňda saklaýar, şeýdip ol gaýtadan soralmaýar. Ol diňe ony saklaýan açarlar toplumy bar ýerde görkezilýär.

## Näbelli host açary

SSH serwerine ilkinji gezek birikeniňizde, onuň host açary `~/.ssh/known_hosts` faýlynda bolmaýar, we `ssh`-yň soraýşy ýaly, dowam etmelimi diýip soralýar.

![Näbelli SSH serweri soragy: serwer, onuň açar görnüşi we barmak yzy, Kabul etmek, Ýazmak we Bes et düwmeleri](shots/host-key.svg)

- *Kabul etmek* açara diňe şu baglanyşyk üçin ynanýar.
- *Ýazmak* ony `~/.ssh/known_hosts` faýlyna hem ýazýar, şeýdip gaýtadan soralmaýar.
- *Bes et* birikmeýär.

Kabul etmezden öň görkezilen barmak yzyny serweriň administratorynyň beren barmak yzy bilen deňeşdiriň.

## Port ugrukdyrmalary

SSH dolandyryjysyndaky *Ugrukdyrmalar* baglanyşygyň port ugrukdyrmalaryny sanawlaýar. *Goşmak*, *Üýtgetmek* we *Pozmak* sanawy üýtgedýär, ol ýazanyňyzda baglanyşyk bilen bilelikde saklanýar.

![Port ugrukdyrmalary gutusy: iki ýerli ugrukdyrma, bir uzakdaky we bir dinamiki SOCKS, Goşmak, Üýtgetmek we Pozmak bilen](shots/port-forwards.svg)

| Görnüşi | Näme edýär |
|---|---|
| *Ýerli (-L)* | Şu kompýuterdäki port serwerden ýetilýän maksada alyp barýar |
| *Uzakdaky (-R)* | Serwerdäki port şu kompýuterden ýetilýän maksada alyp barýar |
| *Dinamiki, SOCKS (-D)* | Şu kompýuterdäki port serwer arkaly SOCKS proksidir |

*Diňleýiş salgysy* we *Diňleýiş porty* baglanyşyklara garaşýan tarap, *Maksat serweri* we *Maksat porty* bolsa olaryň iberilýän ýeri. Dinamiki ugrukdyrmanyň maksady ýok.

## Ýazylan baglanyşyklar

*Gurallar > Ýazylan baglanyşyklar* ähli protokollaryň saklanan baglanyşyklaryny bir gutuda sanawlaýar. *Birikmek* kursordakyny açýar, *Üýtgetmek* ony üýtgedýär, *Goşmak* täze döredýär we *Pozmak* ony aýyrýar. Üýtgeşmeler *OK* bilen çykanyňyzda saklanýar.

![Ýazylan baglanyşyklar gutusy: SFTP, FTP, SMB we S3 boýunça bäş baglanyşyk, her biri ady, protokoly we serweri bilen](shots/saved-links.svg)

*Gurallar > Aýyrmak*, `Alt+H`, baglanyşygy ýapýar; ony görkezip duran panel diske gaýdýar.
