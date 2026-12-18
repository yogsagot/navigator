# Versiyalar nazorati

Versiyalar nazorati plagini Mercurial, Subversion va Jujutsu ishchi nusxalaridagi fayllarni panellarda belgilaydi, xuddi git plagini ularni git uchun belgilagani kabi. Ishchi nusxa katalogida har bir oʻzgargan band nomidan keyin `Parametrlar > Ranglar` boʻlimidagi *VCS* ranglarida harf oladi:

| Harf | Maʼnosi |
|---|---|
| `M` | Oʻzgartirilgan |
| `A` | Qoʻshilgan |
| `D` | Oʻchirilgan yoki diskda yoʻq |
| `R` | Nomi oʻzgartirilgan yoki almashtirilgan |
| `U` | Ziddiyatda |
| `?` | Kuzatilmaydigan (Mercurial va Subversion; Jujutsu har bir faylni kuzatadi) |
| `!` | Eʼtiborsiz qoldirilgan, sozlamalarda bu soʻralganda |

Katalog ostida oʻzgargan narsalarning eng kuchli harfini oladi, shuning uchun oʻzgarishni yuqoridan pastga qarab kuzatib borishingiz mumkin.

Harflar panel oʻz katalogini oʻqiyotganda fonda `hg status`, `svn status` yoki `jj diff --summary` ishga tushirilib oʻqiladi: panel ularni kutmaydi, ular birozdan keyin paydo boʻladi. Panel har safar qayta oʻqilganda (`Ctrl+R`, nusxalashdan keyin, fayl saqlanganda) ular ham qayta oʻqiladi. Ishchi nusxaga hech narsa yozilmaydi va serverdan hech narsa soʻralmaydi: Subversion holati faqat ishchi nusxaning oʻziniki. Jujutsu, har bir `jj` buyrugʻi kabi, avval ishchi nusxaning oʻzgarishlarini qayd etadi.

Har bir tur uchun buyruq oʻrnatilgan boʻlishi kerak (`hg`, `svn`, `jj`); usiz bu turning ishchi nusxalari shunchaki harf koʻrsatmaydi.

## Jujutsu va git birga

`jj git init --colocate` bilan yaratilgan Jujutsu ombori ayni paytda git ombori hamdir va u yerda git plaginining harflari koʻrinadi. Plagin bunday omborni git-ga qoldiradi, agar *colocated_jj* oʻrnatilmagan boʻlsa; oʻrnatilgan boʻlsa, Jujutsu harfi ham git harfining chap tomonida koʻrsatiladi.

## Sozlamalar

`navigator.ini` ichida, `[plugin_vcs]` ostida:

| Sozlama | Nima qiladi |
|---|---|
| `mercurial`, `subversion`, `jujutsu` | Har bir turni yoqadi yoki oʻchiradi (boshida hammasi yoqiq) |
| `colocated_jj` | Ayni paytda git ombori boʻlgan omborda Jujutsu harflari (boshida oʻchiq) |
| `show_ignored` | Eʼtiborsiz qoldirilgan fayllarni `!` bilan belgilaydi (boshida oʻchiq: katta ishchi nusxalarda sekinroq) |
