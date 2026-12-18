# FTP

Shtojca FTP hap në një panel skedarët e një serveri FTP ose FTPS: mund t'i shfletoni, t'i shfaqni dhe t'i redaktoni,
dhe me `F5` t'i kopjoni brenda e jashtë. Nuk ka nevojë të instaloni asgjë: FTP është pjesë e Python-it.

## Hapja e një serveri

`Mjetet > Lidhje > FTP...` (ose *FTP* nën *Lidhja* në listën `Alt+F1`/`Alt+F2`) hap një menaxher lidhjesh si ai i
protokolleve të tjera (faqja *Lidhjet* e Ndihmës), me një rresht më shumë:

- *Enkripto me TLS (FTPS)*: kur është shënuar, seanca dhe të dhënat kalojnë përmes TLS (`ftps://`); kur nuk është,
  FTP i thjeshtë (`ftp://`). Një lidhje e re fillon e pashënuar.

Kur *Përdoruesi* lihet bosh, hyrja bëhet si anonim. Fjalëkalimi kërkohet kur serveri e do, dhe mund të ruhet në
mbajtësen e çelësave të desktopit.

Nga rreshti i komandave: `nav ftp://user@host/dir`, ose `nav ftps://host/`.

## Çfarë funksionon

Listimi, shfaqja, redaktimi, kopjimi brenda e jashtë, krijimi i dosjeve, riemërtimi, fshirja dhe ndryshimi i lejeve
funksionojnë si në disk. Një server që i liston skedarët me `MLSD` jep kohët e tyre të sakta; `LIST` i një serveri
më të vjetër lexohet sa më mirë që të jetë e mundur. Një lidhje që serveri e ndërpret krijohet përsëri.
