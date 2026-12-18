# Snapshot-lar

Snapshot plagini fayl sisteminizin onsuz da saxladığı snapshot-lardan bir qovluğun və ya faylın əvvəlki versiyalarını
göstərir:

| Növ | Haradan gəlir |
|---|---|
| snapper | snapper-in yaratdığı Btrfs snapshot-ları (openSUSE, Fedora və digərləri), tarixləri və təsvirləri ilə |
| Timeshift | Timeshift-in snapshot-ları, Btrfs rejimində və rsync rejimində (başqa diskdə də) |
| ZFS | ZFS data dəstinin snapshot-ları |
| `.snapshot` | NetApp və ya başqa fayl serverinin NFS və ya SMB üzərindən təqdim etdiyi snapshot-lar |

Heç nə dəyişdirilmir: snapshot-lar yalnız oxunur, nəyisə geri qaytarmaq isə adi kopyalamadır.

## Əvvəlki versiyalar

`Disk > Plaginlər > Əvvəlki versiyalar...` aktiv panelin qovluğunu saxlayan snapshot-ları ən yenisi birinci olmaqla
tarix, növ, ad və təsvirlə sıralayır. Qovluq yaranmamışdan əvvəl çəkilmiş snapshot-un yanında *(o vaxt yox idi)*
yazılır. Birini seçin: aktiv panel qovluğun həmin snapshot-dakı halına, digər panel isə qovluğun indiki halına keçir.
Faylı bərpa etmək üçün onu `F5` ilə o biri tərəfə kopyalayın.

Panel artıq snapshot-un içindədirsə, siyahı *Cari versiya* ilə başlayır; o, paneli qovluğun indiki halına qaytarır.

## Snapshot ilə müqayisə et

`Disk > Plaginlər > Snapshot ilə müqayisə et...` eyni qaydada snapshot soruşur, panelləri yan-yana qoyur və
*Sinxronlaşdır* pəncərəsini açır: snapshot ilə indiki vəziyyət arasında fərqlənən hər fayl, hər iki ağacın bütün
dərinliyi boyu. Onun `F5` düyməsi seçilmiş tərəfi o biri tərəfə kopyalayır, `Qovluqları müqayisə et` əmrində olduğu
kimi.

## Faylın versiyaları

Faylın sağ klik menyusundakı (*Plaginlər* altında) *Bu faylın versiyaları* həmin faylın nüsxəsini onu saxlayan hər
snapshot-da, ən yenisi birinci olmaqla sıralayır. Ölçüləri və tarixləri hansıların fərqləndiyini göstərir. `F3` birinə
baxır, `F5` onu geri kopyalayır, `..` isə qovluğa qayıdır.

## Heç nə tapılmadıqda

- Qovluq snapshot-ları olmayan fayl sistemindədir (ext4, LVM snapshot-ları olmayan XFS): göstəriləcək heç nə yoxdur.
- Snapshot-lar root-a məxsusdur. openSUSE-də `/.snapshots` qovluğunu yalnız root oxuya bilər və plagin heç nə
  tapmamaq əvəzinə bunu bildirir. Onları görmək üçün Navigator-u root kimi işə salın və ya istifadəçinizə
  snapshot-ları oxumağa icazə verin.
- ZFS snapshot-ları içərisinə baxılmadan adlarına görə sıralanır, buna görə qovluq yaranmamışdan əvvəl çəkilmiş
  snapshot yalnız onu açdıqda üzə çıxır.
