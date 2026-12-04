# Lidhjet

Si vendoset një panel në një server dhe si ruhen lidhjet që përdorni. Çfarë është çdo lloj vendi dhe mënyrat e tjera
për ta arritur, janë te [Vende përveç diskut](drives.md).

## Menaxheri i lidhjeve

Çdo zë i *Mjetet > Lidhja*, si *SSH (SFTP)* (`Alt+F11`), hap lidhjet e ruajtura për atë protokoll në të majtë dhe
rreshtat e një lidhjeje në të djathtë.

![Kutia e lidhjes SSH: tri lidhje të ruajtura në të majtë, emri, hosti, përdoruesi, porta dhe dosja e të parës në të djathtë](shots/link-manager.svg)

- Kutia hapet me rreshtat bosh. Plotësojini dhe shtypni *Lidhu* për një lidhje që nuk ruhet.
- Zgjidhni një lidhje nën *Ruajtur* për ta vënë në rreshta. Një klikim i dyfishtë lidhet me të.
- *E re* krijon një lidhje të ruajtur, me një emër që mund ta mbishkruani. *Ruaj* ruan atë që ndryshuat; një lidhje
  e ndryshuar shënohet me `*`, dhe largimi nga ajo pyet nëse të ruhet. *Fshi* e heq lidhjen.
- *Lidhu* dërgon panelin aktiv atje. Nga *Mjetet > Guaskë e largët* hap një guaskë në një dritare.

Rreshtat janë ato të [një lidhjeje](#një-lidhje). Secili kujton atë që mbante më parë; `Down` në një rresht hap
historikun e tij.

Menaxheri SSH ka tri të tjera:

- *Opsione ssh* i kalohen `ssh` kur hapet një guaskë e largët.
- *Përcjellje* cakton [përcjelljet e portave](#përcjellje-portash) të lidhjes.
- *Kopjo çelësin* vë një nga çelësat tuaj publikë në server, që lidhjet e mëvonshme të mos kërkojnë fjalëkalim.

*Konfiguro* i menaxherit rclone ekzekuton `rclone config` për të vendosur remote-t.

## Një lidhje

![Kutia e lidhjes SSH e plotësuar: hosti, përdoruesi, porta, dosja dhe emri, dhe Ruaje në listën e lidhjeve](shots/connect.svg)

| Rreshti | Çfarë është |
|---|---|
| *Hosti* | Emri ose adresa e serverit. Për SSH, funksionon një emër `Host` nga `~/.ssh/config`, dhe ajo që thotë skedari plotëson përdoruesin dhe portën e lëna bosh |
| *Përdoruesi* | Përdoruesi me të cilin lidhet |
| *Porta* | Porta, kur nuk është ajo e zakonshme e protokollit |
| *Dosja* | Ku fillon paneli në server |
| *Emri* | Emri me të cilin ruhet lidhja |

Rreshtat ndryshojnë pak nga një protokoll te tjetri: një lidhje FTP ka *Enkripto me TLS*, që e bën FTPS, dhe një
vend GVfs/KIO ka vetëm një *Emri* dhe një *URI*.

*Ruaje në listën e lidhjeve* e ruan lidhjen me emrin e saj, për t'u lidhur sërish me një hap.

## Fjalëkalimet dhe frazat-kalim

Fjalëkalimi i një serveri, ose fraza-kalim e një çelësi privat, kërkohet kur lidhja ka nevojë për të. *Ruaje në
mbajtësen e çelësave* e kujton në mbajtësen e çelësave të desktopit, që të mos kërkohet sërish. Shfaqet vetëm
aty ku ka një mbajtëse çelësash për ta ruajtur.

## Një çelës i panjohur hosti

Herën e parë që lidheni me një server SSH, çelësi i tij i hostit nuk është në `~/.ssh/known_hosts`, dhe ju pyet
nëse do të vazhdoni, siç pyet `ssh`.

![Pyetja Server SSH i panjohur: hosti, lloji i çelësit dhe gjurma e tij, dhe butonat Prano, Ruaj dhe Anulo](shots/host-key.svg)

- *Prano* i beson çelësit vetëm për këtë lidhje.
- *Ruaj* e shkruan edhe në `~/.ssh/known_hosts`, që të mos pyeteni sërish.
- *Anulo* nuk lidhet.

Para se të pranoni, krahasoni gjurmën e shfaqur me një që e keni marrë nga administratori i serverit.

## Përcjellje portash

*Përcjellje* në menaxherin SSH liston përcjelljet e portave të një lidhjeje. *Shto*, *Redakto* dhe *Fshi* e
ndryshojnë listën, që ruhet me lidhjen kur e ruani.

![Kutia Përcjellje portash: dy përcjellje lokale, një e largët dhe një dinamike SOCKS, me Shto, Redakto dhe Fshi](shots/port-forwards.svg)

| Lloji | Çfarë bën |
|---|---|
| *Lokale (-L)* | Një portë në këtë makinë të çon te destinacioni, i arritur nga serveri |
| *E largët (-R)* | Një portë në server të çon te destinacioni, i arritur nga kjo makinë |
| *Dinamike, SOCKS (-D)* | Një portë në këtë makinë është një ndërmjetës SOCKS përmes serverit |

*Adresa e dëgjimit* dhe *Porta e dëgjimit* janë skaji që pret lidhje, ndërsa *Serveri i synuar* dhe *Porta e
synuar* janë ku dërgohen. Një përcjellje dinamike nuk ka destinacion.

## Lidhjet e ruajtura

*Mjetet > Lidhjet e ruajtura* liston lidhjet e ruajtura të çdo protokolli në një kuti. *Lidhu* hap atë nën kursor,
*Redakto* e ndryshon, *Shto* krijon një të re dhe *Fshi* e heq. Ndryshimet ruhen kur dilni me *OK*.

![Kutia Lidhjet e ruajtura: pesë lidhje mbi SFTP, FTP, SMB dhe S3, secila me emrin, protokollin dhe serverin e saj](shots/saved-links.svg)

*Mjetet > Shkëputu*, `Alt+H`, mbyll një lidhje; një panel që e shfaqte kthehet në disk.
