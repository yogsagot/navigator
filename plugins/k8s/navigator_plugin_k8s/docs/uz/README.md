# Kubernetes

Kubernetes plagini podlaringiz konteynerlari ichidagi fayllarni Navigator Docker konteyneri fayllarini ochgani kabi
panelda ochadi: ularni koʻzdan kechiring, koʻring va tahrirlang, `F5` bilan fayllarni ichkariga va tashqariga
nusxalang. U konteynerda shell ham ochadi. Har bir qadam uchun u `kubectl` ni ishga tushiradi, shuning uchun `kubectl`
oʻrnatilgan va klasteringiz uchun sozlangan boʻlishi kerak (`kubectl get pods` ishlashi kerak).

## Podni ochish

`Yordamchi dasturlar > Ulanish > Kubernetes pod...` (yoki `Alt+F1`/`Alt+F2` oynasida *Havola* ostidagi *Kubernetes
pod...*) ulanishlar menejerini ochadi. Saqlangan ulanishlaringiz ostida u joriy kontekst podlarida ishlab turgan
barcha konteynerlarni `namespace/pod/container` koʻrinishida roʻyxatlaydi; birini tanlang va *Bogʻlanish* tugmasini
bosing. `Ctrl+R` roʻyxatni qayta oʻqiydi. *Yangi* tanlanganini saqlangan ulanish sifatida saqlab qoʻyadi.

Buyruq satridan: `nav k8s://CONTEXT/NAMESPACE/POD/CONTAINER/path` yoki joriy kontekstning `default` nomlar fazosi
uchun `nav k8s:///default/`.

## Nima koʻrsatiladi

Dastlabki uch daraja klasterniki:

| Qayerda | Nima roʻyxatlanadi |
|---|---|
| Ildiz | Kontekstning nomlar fazolari |
| Nomlar fazosi | Uning podlari, har biri qachon ishga tushgani bilan. Ishlamayotgan pod ham roʻyxatlanadi, unga kirilganda sababi aytiladi |
| Pod | Uning konteynerlari |
| Konteyner | Uning fayllari, `/` dan boshlab |

Konteyner ichida hammasi Docker konteyneridagidek ishlaydi: koʻrish, tahrirlash, ichkariga va tashqariga nusxalash,
jild yaratish, nomini oʻzgartirish, oʻchirish, atributlar, havolalar. Nomlar fazolari, podlar va konteynerlarning
oʻzini bu yerdan oʻzgartirib boʻlmaydi, faylni esa bir konteynerdan boshqasiga bir qadamda koʻchirib boʻlmaydi (buning
oʻrniga u nusxalanadi va asli oʻchiriladi).

Konteyner fayllarini oʻqish uchun unda shell (`sh`) va odatiy vositalar (`ls`, `stat`, `cat`) boʻlishi kerak.
Distroless konteynerda (faqat dasturning oʻzi bor, distributivsiz obraz) ularning hech biri yoʻq, Navigator buni
aytadi.

## Konteynerda shell

`Yordamchi dasturlar > Masofaviy shell > Kubernetes pod...` xuddi shu ulanishlar menejerida konteyner tanlaydi va u
yerda tanlangan jildda shell ochadi (`kubectl exec -it`), konteynerda `bash` boʻlsa, oʻshani. Shelldan chiqqaningizda
oyna yopiladi; `kubectl` ning oʻzi muvaffaqiyatsiz boʻlganda esa sababini oʻqiy olishingiz uchun ochiq qoladi.

## Kontekstlar

Kontekst manzilning xostidir: `k8s://prod/...` `kubectl` ning `prod` kontekstidan foydalanadi, boʻsh kontekst
(`k8s:///...`) esa joriy kontekstdan. Ikki nuqta yoki qiya chiziq boʻlgan kontekst nomi, masalan, EKS klasterining
nomi, manzilda kodlangan holda yoziladi.
