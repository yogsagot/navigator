# Makrolar

Navigator-də iki növ makro var: istənilən yerdə yazıb təkrar oxutduğunuz düymə makroları və redaktor üçün faylda
yazılan makrolar.

## Düymə makroları

Düymə makrosu yazdığınız düymələrin qeydidir. Onlardan doqquzu var, 1-dən 9-a qədər nömrələnir və bir sessiyadan
digərinə saxlanılır.

| Düymə | Nə edir |
|---|---|
| `Ctrl+J` `R` `1`-dən `9`-a qədər | Həmin makroya yazmağa başlayır |
| Yazı zamanı `Ctrl+J` `R` və istənilən rəqəm | Yazını dayandırır |
| `Ctrl+J` `1`-dən `9`-a qədər | Həmin makronu oxudur |

Düymələri ardıcıl basın: `Ctrl+J`, sonra `R`, sonra rəqəm. Makro yazılarkən saatın yanında `>MACRO<` göstərilir.

İstənilən pəncərədə və ya dialoq pəncərəsində yazdığınız hər şey və yapışdırdığınız mətn qeyd olunur. Dialoq
pəncərəsi açıq olanda yazını başlatmaq və ya dayandırmaq olmur; buna görə pəncərəni yazını başlatdıqdan sonra açın
və dayandırmazdan əvvəl bağlayın.

Konsolda və ya əmr pəncərəsində proqram işləyərkən `Ctrl+J` həmin proqrama gedir.

## Redaktor makroları

Redaktor makrosu adı olan redaktor əmrləri siyahısıdır. [Redaktorda](editor.md) `Ctrl+J` `0` redaktə olunan fayl
üçün makroların siyahısını göstərir və seçdiyinizi oxudur.

Makrolar `macros.ini` faylındadır; onu *Seçimlər > Konfiqurasiya > Makro faylını redaktə et* açır. Bölmə öz
makrolarının aid olduğu faylları `;` ilə ayrılmış maskalarla göstərir. `[*]` bölməsi hər fayl üçündür.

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

Makronun hər sətri bunlardan biridir:

| Sətir | Nə edir |
|---|---|
| `PRINT 'text', n` | Mətni `n` dəfə yazır; `n` buraxıla bilər |
| `GOTOXY x, y` | Kursoru `y` sətrinin `x` sütununa aparır, ikisi də 0-dan sayılır |
| `GOTOX x`, `GOTOY y` | Yalnız sütuna və ya yalnız sətrə aparır |
| `MARK n`, `GOTO n` | 1-dən 9-a qədər `n` nişanını qoyur və ya ora keçir |
| `Command, n` | Redaktor əmrini `n` dəfə icra edir |

`PRINT`-də mətn tək dırnaqda yazılır, dırnağın içində `''` bir dırnaq deməkdir. Dırnaqdan kənarda `^M` idarəedici
simvoldur, burada `Enter`, `#13` isə kodu ilə verilən simvoldur.

Əmr DOS Navigator-in ona verdiyi adla, məsələn `WordLeft`, `MoveUp` və ya `DelChar`, yaxud `keybindings.ini`-dəki
adı ilə, məsələn `word_left` kimi yazılır. Tanınmayan ad atlanılır və sizə hansı olduğu bildirilir.

`;` ilə başlayan sətir şərhdir.
