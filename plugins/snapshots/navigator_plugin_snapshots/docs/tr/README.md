# Anlık görüntüler

Anlık görüntüler eklentisi bir dizinin veya dosyanın önceki sürümlerini, dosya sisteminizin zaten tuttuğu anlık görüntülerden gösterir:

| Tür | Nereden gelir |
|---|---|
| snapper | snapper'ın oluşturduğu Btrfs anlık görüntüleri (openSUSE, Fedora ve diğerleri), tarihleri ve açıklamalarıyla |
| Timeshift | Timeshift'in anlık görüntüleri, Btrfs kipinde ve rsync kipinde (başka bir diskte de) |
| ZFS | Bir ZFS veri kümesinin anlık görüntüleri |
| `.snapshot` | Bir NetApp'in veya başka bir dosya sunucusunun NFS ya da SMB üzerinden sunduğu anlık görüntüler |

Hiçbir şey değiştirilmez: anlık görüntüler yalnızca okunur, bir şeyi geri almak da sıradan bir kopyalamadır.

## Önceki sürümler

`Disk > Eklentiler > Önceki sürümler...` etkin panelin dizinini içeren anlık görüntüleri en yeniden başlayarak tarih, tür, ad ve açıklamayla listeler. Dizin var olmadan önce alınmış bir anlık görüntüde *(o zaman yoktu)* yazar. Birini seçin: etkin panel dizinin o anlık görüntüdeki hâline, diğer panel ise dizinin şimdiki hâline gider. Bir dosyayı geri yüklemek için onu `F5` ile karşı tarafa kopyalayın.

Panel zaten bir anlık görüntünün içindeyken liste *Geçerli sürüm* ile başlar; bu, paneli dizinin şimdiki hâline geri götürür.

## Anlık görüntüyle karşılaştır

`Disk > Eklentiler > Anlık görüntüyle karşılaştır...` aynı şekilde bir anlık görüntü sorar, panelleri yan yana koyar ve *Eşitle* penceresini açar: anlık görüntü ile şimdiki durum arasında farklı olan her dosya, iki ağacın da en altına kadar. Bu penceredeki `F5`, `Dizinleri karşılaştır` içinde olduğu gibi seçili tarafı karşı tarafa kopyalar.

## Bir dosyanın sürümleri

Bir dosyanın sağ tık menüsündeki (*Eklentiler* altında) *Bu dosyanın sürümleri*, o dosyanın kopyasını içeren her anlık görüntüdeki kopyasını en yeniden başlayarak listeler. Boyutları ve tarihleri hangilerinin farklı olduğunu gösterir. `F3` birini görüntüler, `F5` onu geri kopyalar, `..` ise dizine döner.

## Hiçbir şey bulunamadığında

- Dizin anlık görüntüsü olmayan bir dosya sistemindedir (ext4, LVM anlık görüntüleri olmayan XFS): gösterilecek bir şey yoktur.
- Anlık görüntüler root'a aittir. openSUSE'de `/.snapshots` yalnızca root tarafından okunabilir ve eklenti hiçbir şey bulamamak yerine bunu söyler. Onları görmek için Navigator'ı root olarak çalıştırın veya kullanıcınızın anlık görüntüleri okumasına izin verin.
- ZFS anlık görüntüleri içlerine bakılmadan adlarıyla listelenir; bu yüzden dizin var olmadan önce alınmış bir anlık görüntü ancak onu açtığınızda ortaya çıkar.
