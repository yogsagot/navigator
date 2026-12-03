# Makrolar

Navigator'da iki tür makro vardır: kaydedip her yerde oynatabileceğiniz tuşlar ve düzenleyici için bir dosyaya
yazılmış makrolar.

## Tuş makroları

Tuş makrosu, yazdıklarınızın bir kaydıdır. 1'den 9'a kadar numaralanmış dokuz tane vardır ve bir oturumdan
diğerine saklanırlar.

| Tuş | Ne yapar |
|---|---|
| `Ctrl+J` `R` `1` - `9` | O makroya kaydı başlatır |
| Kayıt sırasında `Ctrl+J` `R` ve herhangi bir rakam | Kaydı durdurur |
| `Ctrl+J` `1` - `9` | O makroyu oynatır |

Tuşlara art arda basın: `Ctrl+J`, sonra `R`, sonra rakam. Bir makro kaydedilirken saatin yanında `>MACRO<`
gösterilir.

Herhangi bir pencerede ya da iletişim kutusunda yazdığınız her şey ve yapıştırdığınız her şey kaydedilir. Bir
iletişim kutusu açıkken kayıt başlatılamaz ya da durdurulamaz; bu yüzden kutuyu kaydı başlattıktan sonra açın ve
durdurmadan önce kapatın.

Konsolda ya da bir komut penceresinde bir program çalışırken `Ctrl+J` o programa gider.

## Düzenleyici makroları

Düzenleyici makrosu, adı olan bir düzenleyici komutları listesidir. [Düzenleyicide](editor.md) `Ctrl+J` `0`,
düzenlenen dosyanın makrolarını listeler ve seçtiğinizi oynatır.

Makrolar, *Seçenekler > Yapılandırma > Makro dosyası* ile açılan `macros.ini` dosyasındadır. Bir bölüm,
makrolarının hangi dosyalar için olduğunu `;` ile ayrılmış maskelerle belirtir. `[*]` bölümü her dosya içindir.

```ini
[*]
MACRO Date and time
  InsertDate
  PRINT ' '
  InsertTime
ENDMACRO

[*.c;*.h]
MACRO Block
  PRINT '{'^M'}'
  MoveUp
ENDMACRO
```

Bir makronun her satırı şunlardan biridir:

| Satır | Ne yapar |
|---|---|
| `PRINT 'text', n` | Metni `n` kez yazar; `n` yazılmayabilir |
| `GOTOXY x, y` | İmleci `y` satırının `x` sütununa taşır; ikisi de 0'dan sayılır |
| `GOTOX x`, `GOTOY y` | Yalnızca sütuna ya da yalnızca satıra gider |
| `MARK n`, `GOTO n` | 1'den 9'a kadar `n` işaretçisini koyar ya da ona gider |
| `Command, n` | Bir düzenleyici komutunu `n` kez çalıştırır |

`PRINT` içinde metin tek tırnak arasına yazılır ve tırnakların içindeki `''` bir tırnak işaretidir. Tırnakların
dışında `^M` bir denetim karakteridir (burada `Enter`), `#13` ise koduyla verilen bir karakterdir.

Bir komut, DOS Navigator'daki adıyla (`WordLeft`, `MoveUp` ya da `DelChar` gibi) ya da `keybindings.ini` içindeki
adıyla (`word_left` gibi) yazılır. Bilinmeyen bir ad atlanır ve hangisi olduğu size bildirilir.

`;` ile başlayan bir satır yorumdur.
