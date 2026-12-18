# Sudoku

Şəbəkəni elə doldurun ki, hər sətirdə, hər sütunda və hər 3 × 3 qutuda 1-dən 9-a qədər rəqəmlərin hər biri bir dəfə
olsun. `≡ > Oyunlar > Sudoku` seçin. Hər tapmaca yenidən yaradılır və onun düz bir həlli var.

## Oynamaq

| Düymə | Nə edir |
|---|---|
| Oxlar | Kursoru apar (kənardan o yana keçəndə digər tərəfə dolanır) |
| `1`–`9` | Rəqəmi daxil et; eyni rəqəm yenidən onu silir |
| `Del`, `Backspace`, `0` | Xananı təmizlə |
| `Ins`, `P` | Karandaş rejimini aç və ya bağla: onda rəqəmlər qeyd olur |
| `Alt+1`–`Alt+9` | Qeyd, istənilən rejimdə |
| `F3` | İpucu |
| `F6` | Yoxla |
| `Ctrl+Z`, `Alt+Backspace` / `Ctrl+Y` | Geri al / Təkrar |
| `F2` | Yeni tapmaca |
| `F4` | Ən yaxşı vaxtlar |
| `F5` | Qur |
| `Esc` | Pəncərəni bağla |

Klik xananı seçir. Tapmacanın öz rəqəmləri qalındır və dəyişdirilə bilməz. Öz sətrində, sütununda və ya qutusunda
başqa bir rəqəmlə toqquşan rəqəm qırmızı göstərilir, kursordakı rəqəmin olduğu bütün xanalar isə işarələnir.

**Qeydlər**: xanadakı kiçik rəqəmlər (ən çoxu üçü göstərilir; şəbəkənin altındakı sətir kursordakı xananın bütün
qeydlərini sadalayır). Rəqəm daxil etmək onu ətrafdakı qeydlərdən çıxarır.

**İpucu** bir xananı doldurur və səbəbini deyir: ona sığan yeganə rəqəm, ya da rəqəm üçün öz sətrində, sütununda və
ya qutusunda qalan yeganə yer. **Yoxla** səhv daxil edilmiş xanaları növbəti gedişinizə qədər işarələyir.

## Tapmacaya qayıtmaq

Tapmaca bitməmiş halda pəncərəni bağlasanız və ya Navigator-dan çıxsanız, növbəti dəfə Sudoku-nu açanda o, qoyduğunuz
kimi (qeydlər, vaxt, hər şey ilə) geri qayıdır. `F2` isə əvəzində yenisini başladır.

## Ən yaxşı vaxtlar

Hər çətinlik üçün on ən yaxşı vaxt saxlanılır. İpucu ilə həll edilmiş tapmaca siyahıya düşmür.

## Qur

| Çətinlik | Həll etmək nə tələb edir |
|---|---|
| Asan | Yalnız tək bir rəqəmin sığdığı xanalar; ən azı 36 rəqəm verilir |
| Orta | Həm də sətirdə, sütunda və ya qutuda bir yeri qalmış rəqəmlər |
| Çətin | Bundan çoxu: cütlər, zəncirlər və ya rəqəmi sınamaq |

OK yeni tapmaca yaradır. Çətinlik `navigator.ini`-də `[plugin_sudoku]` altında `difficulty` kimi saxlanılır.
