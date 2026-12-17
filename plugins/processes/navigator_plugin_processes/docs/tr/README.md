# Süreç listesi

*Araçlar > Eklentiler > Süreç listesi* çalışan süreçleri gösterir.

![Süreç listesi penceresi: kullanıcısı, durumu, CPU payı, belleği ve komutuyla sekiz süreç](shots/process-list.svg)

| Tuş | Ne yapar |
|---|---|
| Yazmak, `F4` | Listeyi komutu, adı, kullanıcısı ya da numarası metni içeren süreçlerle sınırlar; `Esc` filtreyi temizler |
| `Ctrl+T` | Süreçleri ebeveynler ve çocuklardan oluşan bir ağaç olarak gösterir |
| `Ctrl+H` | Yalnızca kendi süreçlerinizi gösterir |
| `Ctrl+P`, `Ctrl+U`, `Ctrl+E`, `Ctrl+L`, `Ctrl+Z`, `Ctrl+N` | Numaraya, kullanıcıya, duruma, CPU yüküne, belleğe, komuta göre sıralar |
| `Left`, `Right` | Uzun komutları kaydırır |
| `F3` | Bir sürecin ayrıntılarını gösterir |
| `F7` | Seçtiğiniz bir sinyali gönderir |
| `F8`, `Del` | Sorduktan sonra süreci sonlandırır |
| `Ctrl+R` | Listeyi yeniden okur |

Bir sütunun başlığına tıklamak o sütuna göre sıralar. Bir sinyal izin yetersizliğinden reddedildiğinde onu root
olarak göndermeniz önerilir.

## Sistem monitörü

*Araçlar > Eklentiler > Sistem monitörü* her işlemcinin yükünü, kullanılan belleği ve takas alanını, makinenin bildirdiği
sıcaklıkları ve fan hızlarını gösterir.

![Sistem monitörü penceresi: her işlemci, bellek ve takas için birer çubuk ve iki sıcaklık](shots/system-monitor.svg)
