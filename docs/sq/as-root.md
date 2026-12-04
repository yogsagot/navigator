# Puna si root

Kur një hap në diskun tuaj refuzohet sepse ju mungon leja, Navigator mund ta bëjë përsëri si root. Ai kërkon
fjalëkalimin tuaj përmes `sudo`, ose e lë `pkexec` ta kërkojë. Fjalëkalimi nuk ruhet, por aksesi root mbetet i hapur
për disa minuta pas hapit të tij të fundit dhe mbyllet kur Navigator del.

## Pyetja Si root

Kur refuzohet kopjimi, zhvendosja, fshirja, riemërtimi, krijimi i një dosjeje ose i një lidhjeje, ndryshimi i
atributeve, ruajtja në redaktues ose leximi i një skedari, mesazhi ofron *Si root*: pranë *Kapërce* dhe *Anulo*
kur ka edhe skedarë të tjerë për të vazhduar, si në kopjim ose në fshirje, dhe pranë *Anulo* vetëm në raste të
tjera. Zgjidheni, jepni fjalëkalimin dhe hapi bëhet përsëri si root, po ashtu edhe çdo hap i mëpasshëm i së njëjtës
veprim, pa u pyetur sërish.

Hyrja në një dosje që nuk keni të drejtë ta lexoni sjell të njëjtën pyetje. Pasi t'i përgjigjeni, paneli e liston
dosjen si root: shtegu i saj shfaqet si `root:///path`, dhe kopjimi, fshirja, shikimi, redaktimi e të tjerat
funksionojnë atje si kudo tjetër. Komandat që do të ekzekutoheshin si ju e jo si root, si *Në panel* dhe *Shfaq
lidhjet e forta*, janë gri atje. Ngjitja në një dosje që keni të drejtë ta lexoni e kthen panelin në disk.

## Aksesi root

*Mjetet > Ngri në akses root* kërkon fjalëkalimin një herë dhe e mban aksesin root të hapur: derisa të mbyllet, një
dosje që nuk keni të drejtë ta lexoni hapet si root pa pyetur, dhe [konsola](console.md) ekzekuton një guaskë root
që ndjek panelin. Sa kohë është i hapur, *ROOT* shfaqet në shiritin e menysë pranë orës, dhe në shiritin e tasteve
kur shiriti i menysë është i fshehur ose konsola është e dukshme.

*Mjetet > Mbyll aksesin root* -- i njëjti zë, i riemërtuar sa kohë aksesi root është i hapur -- ose një klikim mbi
*ROOT* e mbyll: panelet që shfletonin si root kthehen në disk dhe konsola kthehet te guaska juaj.

Aksesi root mbyllet edhe vetë kur nuk është përdorur për njëfarë kohe, dhe gjithmonë kur Navigator del.

## Cilësimet

Në faqen [Sistemi](settings.md#sistemi) të cilësimeve:

- *Aksesi root* zgjedh mënyrën për t'u bërë root: *Auto* përdor `sudo`, përndryshe `pkexec`; *sudo* dhe *pkexec*
  përdorin vetëm atë; *Mos e ofro* e çaktivizon. Me *Mos e ofro*, ose kur asnjë nga dy programet nuk është i
  instaluar, asgjë nuk ofron *Si root*.
- *Mbaj root të hapur* është numri i minutave që aksesi root mbetet i hapur pas hapit të tij të fundit. Me `0`
  mbyllet sapo përfundon çdo veprim.

Kur Navigator ekzekutohet tashmë si root, nuk ofrohet asgjë: çdo hap është i root-it.
