# Assistent

Assistant plagini Anthropic-in süni intellekt modeli olan Claude-dan faylları izah etməyi, təsvir etdiyiniz iş üçün
shell əmri yazmağı və commit mesajları yazmağı xahiş edir. O, yalnız əmrlərindən birini seçdiyiniz zaman nəsə
göndərir və sessiyanın ilk sorğusundan əvvəl nə göndərdiyini deyir.

Sizə Claude Console-dan (`console.anthropic.com`) Anthropic API açarı lazımdır. Onu `Seçimlər > Parametrlər > Assistent`
bölməsində *API açarını...* ilə və ya `ANTHROPIC_API_KEY` mühit dəyişənində təyin edin. Anthropic-in əmr sətri aləti
daxil olubsa (`ant auth login`), açar təyin edilmədikdə o istifadə olunur. Sorğuların haqqı açarın hesabından tutulur.

## Əmrlər

| Əmr | Harada | Nə edir |
|---|---|---|
| *Bu faylı izah et* | `Utilitlər > Plaginlər > Assistent`, faylın sağ klik menyusu (*Plaginlər* altında) | Kursorun altındakı faylı göndərir və Claude-un izahını baxışda açır: faylın nə olduğu, necə qurulduğu, nəyin diqqəti çəkdiyi |
| *Bu faylın xülasəsi* | Eyni yerdə | Faylın mahiyyəti bir neçə cümlədə və onun əsas məqamları |
| *Təsvirdən əmr...* | `Utilitlər > Plaginlər > Assistent` | Əmrin nə etməli olduğunu soruşur və Claude-un yazdığı əmri onun nə etdiyini deyən qeydlə birlikdə əmr sətrinə qoyur. **O, işə salınmır**: onu oxuyun, lazım olsa dəyişin və `Enter` düyməsini özünüz basın |
| *Mesaj təklif et (Assistent)...* | Git plagininin Commit pəncərəsi, `Git` menyusu | Hazırlanmış olanı (`git diff --cached`) göndərir və Claude-un yazdığı mesajı mesaj sətrinə qoyur. Commit etməzdən əvvəl onu redaktə edin |

*İzah et* və *Xülasə* cavabları Navigator-un keş qovluğunda saxlanılan Markdown səhifələridir, ona görə də onları
`Fayl baxış tarixçəsi` vasitəsilə yenidən aça bilərsiniz.

## Nə göndərilir

- *İzah et* və *Xülasə*: faylın adı və mətni. Parametrlərdəki həddən (əvvəlcə 256 KiB) böyük fayl barədə soruşulur:
  onun ilk hissəsini göndərə və ya heç nə göndərməyə bilərsiniz. İkili fayllar göndərilmir.
- *Təsvirdən əmr*: yazdığınız mətn, aktiv panelin qovluğunun yolu, shell-inizin və əməliyyat sisteminizin adı. Heç
  bir fayl adı və heç bir fayl məzmunu göndərilmir.
- *Mesaj təklif et*: hazırlanmış dəyişikliklər, eyni həddə qədər.

Hər Navigator sessiyasının ilk sorğusu göndərməzdən əvvəl soruşur və nəyin göndərildiyini və modeli adlandırır.
Navigator başlayanda, qovluq sadalananda və ya fayla baxanda heç nə göndərilmir.

Model cavab verməkdən imtina etdikdə bu sizə deyilir. Opus və Sonnet ilə sorğu Anthropic-in server tərəfindəki
ehtiyat variantını daşıyır: bir model təhlükəsizlik səbəbindən imtina edərsə, onun yerinə Anthropic-in seçdiyi başqa
model eyni sorğu daxilində cavab verir.

## Parametrlər

`Seçimlər > Parametrlər > Assistent`:

| Parametr | Nə edir |
|---|---|
| *Model* | Claude Opus 5.5 (ən bacarıqlısı, əvvəlcə), Sonnet 5.5 (daha sürətli, yarı qiymətinə) və ya Haiku 5.5 (ən sürətlisi və ən ucuzu) |
| *Səy* | Modelin cavab verməzdən əvvəl nə qədər düşündüyü. Əvvəlcə *Orta*; *Yüksək* daha yavaşdır və daha baha başa gəlir, *Aşağı* daha cəlddir |
| *Fayldan göndərilən ən çox* | KiB ilə hədd; fayl bundan böyükdürsə, soruşulur |
| *Sessiyanın ilk sorğusundan əvvəl soruş* | Söndürüləndə fayl çox böyük olmadıqca heç nə soruşulmur |
| *API açarını...* | Açarı təyin edir; *Açar dəstəsində saxla* işarələnibsə, açar masaüstünün açar dəstəsində, əks halda `navigator.ini` faylında adi mətn kimi saxlanılır. Boş açar onu silir. Yanındakı sətir istifadə olunan açarın haradan gəldiyini deyir |
