# HTTP qovluqları

HTTP qovluqları plagini veb serverin qovluq siyahısını paneldə açır: Apache, nginx, lighttpd, Caddy və ya
`python -m http.server` proqramının qovluqdan hazırladığı səhifələri, məsələn, bir distributivin güzgüsünü, bir
yığma serverinin endirmələrini və ya həmkarın paylaşılan qovluğunu. Onların faylları qovluğun faylları kimi
siyahılanır. `F3` birinə baxır, `F5` faylları digər panelə köçürür, `Enter` isə qovluğa daxil olur.

## Açılması

- `Utilitlər > Bağlantı > HTTP qovluğu...` və ya `Alt+F1`/`Alt+F2` qutusunda *Bağlantı* altında *HTTP qovluğu...*:
  ünvanı yazın, məsələn, `https://mirror.example.org/pub/`.
- Başlanğıcda əmr sətrində: `nav https://mirror.example.org/pub/`.

`Alt+H` (Ayrıl) onu, istənilən bağlantı kimi, bağlayır.

## Nə göstərilir

Adlar səhifənin keçidlərindən gəlir: o qovluqdakı bir şeyə aparan hər keçid bir elementdir, `/` ilə bitən isə
qovluqdur. Başqa yerlərə aparan keçidlər, səhifənin çeşidləmə keçidləri və onun üst qovluğu buraxılır. Vaxt və ölçü
səhifənin göstərdiyidir. Bir çox server ölçünü yuvarlaqlaşdırır (`12K`), ona görə paneldəki ölçülər təxmini ola bilər;
baxış və ya köçürmə zamanı serverin dəqiq ölçüsü istifadə olunur.

Server icazə verdikdə `F3` böyük faylı hissə-hissə oxuyur, beləliklə böyük fayl dərhal açılır. Əks halda fayl əvvəlcə
bütöv endirilir. Heç nə yazıla bilməz: panelə köçürmə, silmə, adını dəyişmə və qovluq yaratma boz görünür.

## Parollar

Parol soruşan server ünvanda istifadəçi adı tələb edir: `https://ann@files.example.org/private/`. Navigator onda
parolu soruşur və *Açar dəstəsində saxla* onu iş masasının açar dəstəsində saxlayır. O yalnız həmin serverə göndərilir
və serverin yönləndirdiyi yerə ötürülmür.

Parol tələb edən hər şey üçün `https://` ünvanlarına üstünlük verin: `http://` üzərindən parol şifrələnmədən gedir.
