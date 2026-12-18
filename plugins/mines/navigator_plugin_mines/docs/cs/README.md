# Miny

Hra s minovým polem: některá políčka pole skrývají miny. Odkryjte všechna políčka, která nejsou minou; odkryté políčko
ukáže, kolik min se ho dotýká. Odkryjete-li minu, hra je prohraná. Zvolte `≡ > Hry > Miny`.

## Hraní

Vaše první políčko nikdy není mina a odkryje oblast, od které můžete začít. Políčko bez min kolem odkryje i své sousedy.
Políčko, kterým jste si jisti, označte vlajkou; počítadlo nad polem ukazuje zbývající miny bez vašich vlajek.

| Myš | Co dělá |
|---|---|
| Levé tlačítko | Odkryje políčko. Na odkrytém čísle, kolem něhož jsou všechny vlajky položeny, odkryje všechna ostatní políčka kolem |
| Pravé tlačítko | Označí políčko vlajkou; znovu otazníkem (viz Volby); znovu ničím |
| Prostřední tlačítko | Odkryje okolí odkrytého čísla, jako na něm levé tlačítko |

| Klávesa | Co dělá |
|---|---|
| Šipky, `Home`, `End`, `PgUp`, `PgDn` | Přesouvají kurzor |
| `Space`, `Enter` | Odkryje políčko, nebo okolí odkrytého čísla |
| `F`, `Ins` | Vlajka, otazník, nic |
| `F2` | Nová hra |
| `F4` | Rekordy |
| `F5` | Volby |
| `Esc` | Zavře okno |

Hodiny se spustí prvním políčkem a stojí, dokud jste v jiném okně.

## Nejlepší časy

Pro každé pole se uchovává deset nejlepších časů. Čas dost dobrý na to, aby se dostal do seznamu, se zeptá na vaše
jméno.

## Volby

| Volba | Co dělá |
|---|---|
| Pole | Začátečník (9 × 9, 10 min), Pokročilý (16 × 16, 40 min), Expert (30 × 16, 99 min) nebo Vlastní |
| Šířka, Výška, Miny | Vlastní pole: 5 až 30 políček na šířku, 5 až 16 na výšku, nejméně jedna mina a jedno volné políčko |
| Otazníky | Druhé klepnutí pravým tlačítkem na vlajku z ní udělá otazník; je-li volba vypnutá, vlajku odstraní |

OK začne novou hru. Ukládají se v `navigator.ini` v sekci `[plugin_mines]`.
