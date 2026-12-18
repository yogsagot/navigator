# SMB (ndarje Windows)

Shtojca SMB hap në një panel skedarët e një ndarjeje Windows ose Samba: mund t'i shfletoni, t'i shfaqni dhe t'i
redaktoni, dhe me `F5` t'i kopjoni brenda e jashtë. Ajo ka nevojë për paketën Python `smbprotocol`, të cilën e sjell
instalimi i shtojcës.

## Hapja e një ndarjeje

`Mjetet > Lidhje > SMB (ndarje Windows)...` (ose *SMB* nën *Lidhja* në listën `Alt+F1`/`Alt+F2`) hap një menaxher
lidhjesh si ai i protokolleve të tjera (faqja *Lidhjet* e Ndihmës). Emri i parë në rreshtin *Ndarja/dosja* është
ndarja, dhe ajo që vjen pas tij një dosje brenda saj: `public/docs`. Kur lihet bosh, paneli liston ndarjet e
serverit.

Fjalëkalimi kërkohet kur serveri e do, dhe mund të ruhet në mbajtësen e çelësave të desktopit. Pa *Përdoruesi*,
Navigator lidhet si mysafir, ose me një biletë Kerberos që e keni tashmë.

Nga rreshti i komandave: `nav smb://user@server/share/dir`.

## Çfarë funksionon

Listimi, shfaqja, redaktimi, kopjimi brenda e jashtë, krijimi i dosjeve, riemërtimi dhe fshirja funksionojnë si në
disk. Lejet e Windows nuk shfaqen dhe nuk ndryshohen.
