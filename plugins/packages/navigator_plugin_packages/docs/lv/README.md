# Pakotnes

Pakotņu spraudnis parāda, no kuras instalētās pakotnes nācis fails, un ļauj pārlūkot, ko katra pakotne instalējusi. Tas nolasa pašas sistēmas pakotņu datubāzi: dpkg datubāzi Debian un Ubuntu, pacman datubāzi Arch, rpm datubāzi Fedora un openSUSE sistēmās.

## Pakotnes kolonna

Logs *Kolonnu iestatīšana* (`Alt+K`) detalizētajam skatam piedāvā kolonnu *Pakotne*, sākumā izslēgtu: pakotni, kas instalējusi katru failu. Failiem, kurus nav instalējusi neviena pakotne, un direktorijām, kas kopīgas vairākām pakotnēm, nekas netiek rādīts. `Alt+B` (kārtošana) piedāvā *pēc pakotnes*.

Pirmo reizi, kad kolonna tiek parādīta, pakotņu datubāze tiek nolasīta fonā, kas sistēmā ar daudzām pakotnēm aizņem dažas sekundes; kad tas paveikts, kolonna aizpildās. Atkārtoti tā tiek nolasīta tikai pēc tam, kad pakotnes instalētas vai noņemtas.

## Šī faila pakotne

*Šī faila pakotne* faila konteksta izvēlnē (zem *Spraudņi*) parāda, kura pakotne to instalējusi, kopā ar tās versiju, un piedāvā parādīt visus šīs pakotnes failus kā meklēšanas sarakstu, lai tos skatītu vai kopētu; `..` atgriež direktorijā.

Sistēmā, kur `/bin` ir saite uz `/usr/bin`, fails tiek atrasts neatkarīgi no tā, kuru no abiem ceļiem tā pakotne norādījusi.

## Instalētās pakotnes

`Rīki > Savienojumi > Instalētās pakotnes...` vai adrese `pkg:///` atver paneli ar visām instalētajām pakotnēm un to instalēto izmēru. Pakotnes iekšpusē ir tās instalētie faili savās direktorijās, tādi, kādi tie tagad ir diskā: `F3` vienu no tiem skata, bet `F5` to nokopē ārā. Tur neko nevar mainīt.

Tajā panelī *Pāriet uz failu diskā* konteksta izvēlnē (zem *Spraudņi*) aizved paneli uz vietu, kur fails patiešām atrodas.
