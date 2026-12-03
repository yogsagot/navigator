# Kullanıcı menüsü ve dosya ilişkilendirmeleri

## Kullanıcı menüsü

`F2` kendi komutlarınızdan oluşan bir menü açar. Navigator panelin dizininde ve onun üstündeki her dizinde
`.navigator-menu.ini` adlı bir dosya arar; bu *yerel* menüdür. Böyle bir dosya yoksa *genel* menüyü, yani
Navigator'ın yapılandırma dizinindeki `menu.ini`'yi kullanır.

![Navigator ile gelen kullanıcı menüsü: dört komut ve beş alt menü](shots/user-menu.svg)

Menüde `F2` yerel ve genel menü arasında geçiş yapar, `F4` ise gösterileni düzenleyicide açar.
*Seçenekler > Genel menü tanımı* ve *Yerel menü tanımı* da onları düzenler.

### Menü yazmak

```ini
# A comment
~S~how the file = less !.!

[Archive]
~P~ack this file = tar czf !.tar.gz !.!
-
~L~ist = tar tf !.!
```

- `Caption = command` bir öğedir. Altındaki girintili satırlar aynı öğenin başka komutlarıdır.
- `[Name]` bir alt menü başlatır, `[Name/Inner]` ise onun içinde bir alt menü.
- Yalnızca `-` içeren bir satır bir ayırıcıdır.
- Bir harften önceki `~` o harfi öğenin kısayol tuşu yapar. `F1` ile `F12` arasındaki bir tuşla ve bir boşlukla
  başlayan bir başlık o tuşla seçilir.

Şunlar etkin paneldeki imlecin altındaki dosyanın yerine geçer:

| Yazdığınız | Dönüştüğü |
|---|---|
| `!` | Uzantısız ad |
| `.!` | Noktasıyla birlikte uzantı |
| `!.!` | Adın tamamı |
| `!\` | `/` ile biten dizin |
| `!/` | Sondaki `/` olmadan dizin |
| `!!` | Bir `!` |

`!` yerine `$` ile yazılan aynıları diğer paneldeki dosyanın yerine geçer; bu yüzden kendi `$` işaretiniz için `$$`
yazın. `%1` etkin panelin işaretli adlarını listeleyen bir dosyadır, `%2` ise diğer panelinkileri.

`%3` ile `%9` arası, öğe çalışırken size sorulan kelimelerdir. `<Title` satırı soruya bir başlık verir, `<=text`
ise başlangıç olarak bir yanıt doldurur.

Adlar gerektiği yerde kabuk için tırnak içine alınır; bu yüzden onları tırnağa almayın. Komutlar, siz yazmışsınız
gibi konsolun kabuğunda çalışır.

## Dosya ilişkilendirmeleri

Yapılandırma dizinindeki beş dosya daha her dosya türünün nasıl ele alınacağını belirler. Her birinde dosya maskesi
başına bir bölüm vardır.

| Dosya | Neye karar verir | Nereden düzenlenir |
|---|---|---|
| `extensions.ini` | `Enter`'ın bir dosya için neyi çalıştıracağı | *Seçenekler > Uzantı dosyası* |
| `viewers.ini` | `F3`'ün görüntüleyici yerine neyi çalıştıracağı | *Seçenekler > Görüntüleyiciler* |
| `editors.ini` | `F4`'ün düzenleyici yerine neyi çalıştıracağı | *Seçenekler > Editörler* |
| `quickrun.ini` | `Ctrl+Shift+F1` ile `Ctrl+Shift+F10` arasındakilerin neyi çalıştıracağı | *Seçenekler > Hızlı çalıştırma dosyası* |
| `highlight.ini` | Düzenleyicinin ve görüntüleyicinin bir dosyayı nasıl renklendireceği ve düzenleyicinin o dosya için seçenekleri | *Seçenekler > Vurgu dosyası* |

`Alt+F3` her zaman Navigator'ın kendi görüntüleyicisini kullanır. `F4` Navigator'ın düzenleyicisini kullanırken
`Alt+F4` `editors.ini`'deki programı kullanır, ya da tam tersi; bkz. [düzenleyici](editor.md#dosya-açma). Her
dosya, Navigator ilk kez başladığında örneklerle yazılır. `highlight.ini`, [Sözdizimi
vurgulama](editor.md#sözdizimi-vurgulama) altında anlatılır.
