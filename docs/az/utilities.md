# Utilitlər

## Proses siyahısı

*Utilitlər > Proses siyahısı* işləyən prosesləri göstərir.

![Proses siyahısı pəncərəsi: səkkiz proses, onların istifadəçisi, vəziyyəti, CPU payı, yaddaşı və əmri](shots/process-list.svg)

| Düymə | Nə edir |
|---|---|
| Yazı, `F4` | Siyahını əmri, adı, istifadəçisi və ya nömrəsi mətni ehtiva edən proseslərə süzür; `Esc` təmizləyir |
| `Ctrl+T` | Prosesləri valideyn və uşaq ağacı kimi göstərir |
| `Ctrl+H` | Yalnız öz proseslərinizi göstərir |
| `Ctrl+P`, `Ctrl+U`, `Ctrl+E`, `Ctrl+L`, `Ctrl+Z`, `Ctrl+N` | Nömrə, istifadəçi, vəziyyət, CPU yükü, yaddaş, əmr üzrə sıralayır |
| `Left`, `Right` | Uzun əmrləri sürüşdürür |
| `F3` | Prosesin təfsilatlarını göstərir |
| `F7` | Seçdiyiniz siqnalı göndərir |
| `F8`, `Del` | Prosesi soruşduqdan sonra bitirir |
| `Ctrl+R` | Siyahını yenidən oxuyur |

Sütunun başlığına klik onu üzrə sıralayır. Siqnal icazə çatmadığından rədd edildikdə, onu root kimi göndərmək
təklif olunur.

## Xidmətlər

*Utilitlər > Xidmətlər* sistemin xidmətlərini systemd, OpenRC, runit və ya SysVinit vasitəsilə siyahılayır və
idarə edir.

![Xidmətlər pəncərəsi: yeddi unit, onların vəziyyəti və açılışda başlayıb-başlamadığı](shots/services.svg)

| Düymə | Nə edir |
|---|---|
| `Enter` | Xidmətin təfsilatlarını göstərir |
| `F3` | Jurnalını göstərir və izləyir |
| `F4` | Konfiqurasiyasını redaktə edir |
| `F5`, `F6`, `F7` | Başladır, yenidən başladır, yenidən yükləyir |
| `F8`, `Del` | Soruşduqdan sonra dayandırır |
| `Ctrl+E`, `Ctrl+D` | Açılışda başlamağı qoşur və söndürür |
| `Ctrl+U` | Öz xidmətlərinizi göstərir |
| `Ctrl+A` | Hər növ unit-i göstərir |
| `Ctrl+S` | Siyahını süzür |
| `Ctrl+R` | Siyahını yenidən oxuyur |

Sistem xidmətini dəyişmək adətən root tələb edir; bu, sizə təklif olunur.

## Sistem monitoru

*Utilitlər > Sistem monitoru* hər prosessorun yükünü, istifadə olunan yaddaşı və swap-ı, həmçinin maşının
bildirdiyi temperaturları və ventilyator sürətlərini göstərir.

![Sistem monitoru pəncərəsi: hər prosessor, yaddaş və swap üçün zolaq və iki temperatur](shots/system-monitor.svg)

## Mühitin redaktəsi

*Utilitlər > Mühiti redaktə et* Navigator-dan başladılan proqramlara verilən mühit dəyişənlərini göstərir və
onları dəyişməyə imkan verir.

![Mühit dəyişənləri redaktoru: siyahıda dəyişənlər və kursorun altındakı dəyişənin dəyəri](shots/environment.svg)

- *Dəyişənlər* adları siyahılayır. Kursorun altındakının dəyəri *Dəyər* sətrindədir, orada onu redaktə edə
  bilərsiniz.
- *Ad dəyiş* dəyişənə başqa ad verir.
- *Əlavə* yeni dəyişən əlavə edir.
- *Sil* kursorun altındakı dəyişəni silir.
- *OK* dəyişiklikləri saxlayır; *Ləğv et* hamısını atır.

Dəyişikliklər bundan sonra Navigator-un başlatdığı proqramlara çatır: xarici baxış və redaktora, istifadəçi
menyusunun əmrlərinə və konsoldakı shell-ə. Onlar Navigator-dan çıxanadək qalır.

## Sistem məlumatı

*Utilitlər > Sistem məlumatı* maşının nə olduğunu göstərir: *Ana plata* və prosessor, *Disklər*, *Yaddaş* və
*Digər* altında sistem, onun nüvəsi, host adı və nə qədər işlədiyi.

![Sistem məlumatı pəncərəsi: ana plata, disklər, yaddaş və sistem](shots/system-information.svg)

## Təqvim

*Utilitlər > Təqvim* ayı göstərir, bu gün işarələnib. Həftələrin altında kursorun altındakı gün
[Ölkə](settings.md#ölkə) parametrlərinin tarix formatında yazılıb.

![2026-cı ilin yanvarını göstərən Təqvim pəncərəsi](shots/calendar.svg)

| Düymə | Nə edir |
|---|---|
| Oxlar | Gündən-günə hərəkət edir |
| `PgUp`, `PgDn` | Əvvəlki və sonrakı ay |
| `Ctrl+PgUp`, `Ctrl+PgDn` | Əvvəlki və sonrakı il |
| `M`, `Y` | Ayı və ya ili siyahıdan seçir |
| `T` | Bu günə keçir; həmçinin *Bugünkü tarixə keç* düyməsi |
| `C` | Digər təqvim ilə Qriqorian təqvimi arasında dəyişir |
| `Esc` | Təqvimi bağlayır |

*Təqvim* menyusunda eyni əmrlər və daha ikisi var. *Təqvim sistemi* ayı başqa təqvimdə göstərir, məsələn
ivrit, islam və ya fars təqvimində. *Təqvim görünüşü* Qriqorian ayın yanında onun nəyinin göstəriləcəyini
bildirir: yalnız onun ayı, Qriqorian ayın altında onda yazılmış gün, onun ayı və altında yazılmış Qriqorian gün
və ya iki ay yan-yana.

## Simvol cədvəli

`Ctrl+B` və ya *Utilitlər > Simvol cədvəli* simvol tapır və kursorun olduğu yerə yazır.

![Simvol cədvəli pəncərəsi: solda bloklar, Basic Latin simvolları və seçilmişin adı və kodları](shots/character-table.svg)

- *Axtar* simvolları adı ilə tapır, məsələn `arrow` və ya `euro`.
- Soldakı siyahı simvol qrupunu seçir, altındakı sətir isə qrupları ada görə daraldır.
- Sağdakı şəbəkə qrupu göstərir. Kursorun altındakı simvol aşağıda təsvir olunur.
- *Daxil et* simvolu yazır, *Kopya* isə mübadilə buferinə qoyur.

Sadə ASCII simvollarına qurulmuş terminalda cədvəl DOS Navigator-un *ASCII Chart*-ıdır: 256 simvol, kursorun
altındakının kodu onluq və hex yazılışda.

## SmartPad

`Alt+Q` və ya `≡` menyusundakı *SmartPad* bir sessiyadan o birinə saxlanan qeyd dəftərini açır. Hər açılanda
sonuna tarix və vaxt sətri əlavə edir və kursoru onun altına qoyur, beləliklə dəftər jurnal kimi oxunur. O,
[redaktor](editor.md) pəncərəsidir və bağlayanda özünü saxlayır.

## Sistem menyusu

Menyu zolağının sol ucundakı `≡` menyusunda Navigator-a bütövlükdə aid olanlar var.

| Bənd | Nə edir |
|---|---|
| *Haqqında* | Versiyanı, lisenziyanı və müəllifi göstərir |
| *Əmr palitrası* | İstənilən [əmri](windows.md#əmr-paleti) bir neçə hərfinə görə tapır |
| *Ekranı yenilə* | Başqa proqramın üstündə qoyduqlarını örtərək bütün ekranı yenidən çəkir |
| *Ekran istirahəti* | Ekran qoruyucusunu indi başladır |
| *Ekran tutucu*, `Shift+Alt+Ins` | Ekranın düzbucaqlısını mübadilə buferinə köçürür |
| *İstifadəçi ekranı*, `Alt+F5` | Düymə basılanadək [konsolu](console.md#konsol) göstərir |
| *Çıxış pəncərəsi*, `Ctrl+O` | Konsolda yazmaq üçün pəncərələri yığışdırır və onları qaytarır |
| *SmartPad*, `Alt+Q` | [Qeyd dəftərini](#smartpad) açır |
| *Zibil qutusu aç/bağla* | Silmək üçün faylların atıldığı zibil qutusunu göstərir və ya gizlədir |
| *Oyunlar > Tetris və Pentix*, `Alt+F9` | [Oyunu](game.md) açır |

`Alt+X` Navigator-dan çıxır. Əvvəlcə soruşur; sualdakı *Bir daha soruşma* və ya
[Təsdiqlər](settings.md#təsdiqlər) səhifəsindəki *Çıxışın təsdiqi* sualı söndürür.
