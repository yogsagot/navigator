# Klondaiko pasjansas

Pasjansas vienam žaidėjui. Pasirinkite `≡ > Žaidimai > Klondaiko pasjansas`.

## Taisyklės

Kaladė išdalijama į septynis stulpelius, kiekvieno paskutinė korta atversta; likusios kortos sudaro atsargą viršuje
kairėje. Visas 52 kortas reikia perkelti į keturias bazes viršuje dešinėje: kiekviena prasideda tūzu ir auga viena
mastimi iki karaliaus.

- Stulpeliuose korta dedama ant kitos spalvos kortos, kuri vienu rangu aukštesnė (raudona 7 ant juodos 8). Taip
  sudėta seka juda kartu.
- Į tuščią stulpelį galima dėti tik karalių (su viskuo, kas ant jo sudėta).
- Kai stulpelio atverstos kortos nukeliamos, po jomis esanti korta atsiverčia.
- Atsarga dalija kortas į šalia esančią atverstų kortų krūvelę po vieną arba po tris (žr. Nustatymai); žaisti galima
  tik viršutine krūvelės korta. Kai atsarga tuščia, ji paima krūvelę atgal ir dalija iš naujo.

## Žaidimas

Pele: spustelėkite kortą, kad ją paimtumėte kartu su ant jos esančiomis kortomis; spustelėkite krūvą, kad jas ten
padėtumėte. Spustelėjus atsargą traukiama korta. Dukart spustelėjus korta siunčiama į jos bazę.

| Klavišas | Ką daro |
|---|---|
| `Left`, `Right` | Perkelia žymeklį nuo krūvos prie krūvos |
| `1`–`7` | Pereina į tą stulpelį |
| `Up`, `Down` | Stulpelyje parenka kortą, kurią paimti (o su ja ir esančias žemiau jos) |
| `Enter` | Paima arba padeda ant žymeklio krūvos |
| `Esc` | Padeda atgal tai, ką paėmėte (kai nieko nepaimta: uždaro langą) |
| `Space` | Traukia kortą iš atsargos |
| `F`, `Ins` | Siunčia žymeklio kortą į jos bazę |
| `Ctrl+Z`, `Alt+Backspace` | Anuliuoti |
| `F3` | Sudėti likusias: kai visos kortos atverstos, visa, kas liko, savaime sukeliama į bazes |
| `F2` | Naujas dalijimas |
| `F4` | Rezultatai |
| `F5` | Nustatymai |

Paimtos kortos rodomos geltonai. Stulpelio užverstos kortos suglaudžiamos į vieną kortą su jų skaičiumi ant jos.
Ėjimai ir laikas rodomi virš stalo; laikrodis pradeda eiti nuo jūsų pirmo ėjimo ir sustoja, kol esate kitame lange.

## Rezultatai

Kiekvienam traukimo būdui: sužaisti ir laimėti dalijimai, greičiausias laimėjimas ir laimėjimas mažiausiu ėjimų
skaičiumi. Dalijimas laikomas sužaistu, kai jame atlikote ėjimą.

## Nustatymai

*Traukti*: *Po vieną kortą* arba *Po tris kortas (sunkiau)*. OK dalija iš naujo. Tai saugoma `navigator.ini` kaip
`draw` skyriuje `[plugin_klondike]`.
