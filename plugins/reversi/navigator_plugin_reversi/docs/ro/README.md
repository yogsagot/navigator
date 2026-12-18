# Reversi

Un joc pe tablă pentru două părți, negrele și albele. Jucați contra calculatorului sau contra altei persoane la aceeași tastatură. Alegeți `≡ > Jocuri > Reversi`.

## Regulile

Fiecare mutare pune o piesă de culoarea dumneavoastră pe o căsuță goală, astfel încât să prindă o linie dreaptă (orizontală, verticală sau diagonală) de piese ale celeilalte părți între ea și o altă piesă a dumneavoastră. Fiecare piesă prinsă se întoarce în culoarea dumneavoastră. Negrele mută primele. O parte care nu are mutare dă pas; când niciuna dintre părți nu mai poate muta, jocul se termină și câștigă partea cu mai multe piese.

## Jocul

Căsuțele pe care puteți muta sunt marcate cu un punct mic.

| Tastă | Ce face |
|---|---|
| Săgeți | Mută cursorul |
| `Enter`, `Space` | Joacă pe căsuța cursorului |
| `Ctrl+Z`, `Alt+Backspace` | Anulare: contra calculatorului, înapoi până la ultima dumneavoastră mutare |
| `F2` | Un joc nou |
| `F4` | Bilanțul dumneavoastră contra calculatorului |
| `F5` | Configurare |
| `Esc` | Închide fereastra |

Un clic pe o căsuță joacă acolo. Piesele fiecărei părți sunt numărate deasupra tablei. Sub ea, fereastra spune cine este la mutare, ce căsuță a jucat calculatorul, când o parte dă pas și cine a câștigat. Ultima mutare a calculatorului este afișată pe o altă culoare.

## Rezultate

Partidele pe care le-ați câștigat, pierdut și terminat la egalitate contra calculatorului sunt păstrate pentru fiecare nivel.

## Configurare

| Opțiune | Ce face |
|---|---|
| Adversar | Calculatorul sau Altă persoană (jucați pe rând la tastatură) |
| Nivel | Ușor (vede o mutare înainte și nu are mereu dreptate), Normal (trei mutări înainte), Greu (se gândește până la o secundă pe mutare, cât de departe ajunge) |
| Jucați cu | Negrele, care mută primele, sau Albele |

OK începe un joc nou. Sunt păstrate în `navigator.ini` sub `[plugin_reversi]`.
