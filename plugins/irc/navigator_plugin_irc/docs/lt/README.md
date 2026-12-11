# IRC klientas

![IRC tinklo langas: kortelė jo būsenai, kiekvienam kanalui ir kiekvienam privačiam pokalbiui, kanalo eilutės su jo nariais šalia ir eilutė, kurioje rašoma](shots/irc-channel.svg)

IRC klientas kalba IRC taip, kaip mIRC: langas kiekvienam tinklui, su kortele tinklo būsenai ir po vieną kiekvienam
kanalui ir kiekvienam privačiam pokalbiui. Kanalo nariai išvardyti šalia jo eilučių, o tai, kas įvesta eilutėje
apačioje, pasakoma rodomoje kortelėje arba įvykdoma, jei tai `/command`. *Įrankiai > Papildiniai > IRC klientas*
turi:

| Punktas | Ką daro |
|---|---|
| *Jungtis...* | Įrašytas tinklas arba įvestas serveris (`irc.example.net`, `irc.example.net:6667`, `irc.example.net:+6697`) ir slapyvardis, kurį naudoti |
| *Tinklai...* | Įrašyti tinklai: jų serveriai, slapyvardžiai, slaptažodžiai ir kanalai, prie kurių jie jungiasi |
| *Persiuntimai* | Per DCC gauti ir išsiųsti failai, kiek kiekvienas pažengęs arba kaip baigėsi |

Jau atvertas tinklas iškeliamas į priekį, o ne atveriamas dar kartą. Serveris, įvestas be prievado, pasiekiamas per
TLS prievadu 6697; `+` prieš prievadą prašo TLS jame, o prievaduose 6697 ir 7000 jis yra visada.

## IRC langas

Kortelės yra viršutinėje eilutėje: pirmiausia tinklo būsena, paskui kanalai ir privatūs pokalbiai ta tvarka, kuria
buvo atverti. Kortelė, kurioje yra kas nors nauja, pažymima; kanalas, kuriame klientas nebėra, rodomas skliaustuose.
Eilutė po kortelėmis yra kanalo tema, o būsenoje -- serveris ir jo delsa.

| Klavišas | Ką daro |
|---|---|
| `Enter` | Pasako, kas įvesta, arba įvykdo `/command` |
| `Up`, `Down` | Kas šioje kortelėje įvesta anksčiau |
| `Tab` | Užbaigia žodį prieš žymeklį: slapyvardį (paskutiniai kalbėję pirmiausia; eilutės pradžioje su `: ` po jo), `#channel` arba `/command`. Dar kartą `Tab` siūlo kitą |
| `PgUp`, `PgDn` | Slenka eilutes; kai paslinkta aukštyn, tai, kas ateina, skaičiuojama apačioje dešinėje |
| `Ctrl+End` | Atgal į naujausią eilutę |
| `Ctrl+Tab`, `Ctrl+Shift+Tab` | Kita kortelė, ankstesnė |
| `Alt+1`...`Alt+9` | To numerio kortelė |
| `Ctrl+W` | Užveria kortelę: kanalas paliekamas, privatus pokalbis pamirštamas; būsenoje užveriamas langas |

Kiekviena kortelė išlaiko tai, kas joje buvo įvesta iki pusės. Lango meniu *IRC* turi *Prisijungti...*, *Atverti
privatų pokalbį...*, *Slapyvardis...*, *Išėjęs*, *Kanalų sąrašas*, korteles, *Pokalbis su slapyvardžiu* ir *Whois
slapyvardžiui* slapyvardžiui po sąrašo žymekliu, *Jungtis iš naujo*, *Atsijungti* ir *Užverti*; `Enter` ant
slapyvardžio sąraše atveria su juo privatų pokalbį. Užveriant prijungtą langą pirmiausia klausiama, paskui tinklas
paliekamas su išėjimo žinute.

Eilutė, neprasidedanti `/`, pasakoma kortelei. Šios komandos yra paties kliento; bet kuri kita siunčiama serveriui
taip, kaip įvesta (`/knock #channel` yra `KNOCK #channel`), o `//text` pasako tekstą kartu su pasviruoju brūkšniu.

| Komanda | Ką daro |
|---|---|
| `/join #channel [key]` | Prisijungia prie kanalo (`#` galima praleisti); prie kelių -- per kablelius |
| `/part [#channel] [reason]` | Palieka kanalą |
| `/msg nick text`, `/query nick [text]` | Pasako ką nors privačiai; `/query` atveria jo kortelę |
| `/me text` | Veiksmas: *\* me moja* |
| `/notice target text`, `/ctcp nick command` | Pranešimas, CTCP užklausa (`VERSION`, `PING`, `TIME`) |
| `/nick newnick` | Pakeičia slapyvardį |
| `/topic [text]` | Parodo arba nustato kanalo temą |
| `/kick nick [reason]`, `/ban nick`, `/kb nick [reason]` | Išmeta, užblokuoja (slapyvardis tampa `nick!*@*`), abu |
| `/op`, `/deop`, `/voice`, `/devoice nick...` | Suteikia arba atima `@` ir `+` |
| `/mode [target] modes`, `/invite nick [#channel]` | Režimai; kvietimas |
| `/whois nick`, `/names [#channel]`, `/list [mask]` | Kas kažkas yra; kas yra kanale; serverio kanalai |
| `/away [text]`, `/back` | Išėjęs su žinute, ir grįžęs |
| `/dcc send nick [file]`, `/dcc chat nick` | Siunčia failą, siūlo pokalbį (žr. *DCC* toliau) |
| `/clear`, `/close` | Išvalo kortelę (čia, ne jos žurnalą); užveria ją |
| `/quit [reason]` | Palieka tinklą; langas lieka |
| `/raw line` | Siunčia eilutę serveriui tokią, kokia yra |

Kitų siunčiamą paryškintą tekstą ir spalvas rodo taip, kaip mIRC (nustatymas *Rodyti mIRC spalvas* juos išjungia).
Norėdami juos siųsti, rašykite `%B` paryškinimui, `%C` ir spalvos numerį spalvai (`%C4red`), `%I` kursyvui, `%U`
pabraukimui, `%R` inversijai, `%O` visiems jiems baigti ir `%%` procento ženklui: `Ctrl+B` ir `Ctrl+K` yra paties
Navigator klavišai.

Eilutė, kurioje paminėtas slapyvardis ar vienas iš *Paryškinimo žodžiai*, yra paryškinimas: ji atitinkamai
nuspalvinama, jos kortelė pažymima, suskamba terminalo skambutis, o kol terminalas nėra priekyje, apie tai praneša
darbalaukio pranešimas. Privati žinutė irgi laikoma paryškinimu.

## Tinklai

*Tinklai...* išvardija įrašytus tinklus, laikomus faile `networks.toml` papildinio duomenų kataloge
(`~/.local/share/navigator/plugin-data/irc/`). *Pridėti...* ir *Keisti...* atveria vieną tinklą:

- *Serveriai*: bandomi paeiliui, atskirti kableliu, rašomi taip, kaip juos priima *Jungtis...*.
- *Slapyvardis* ir *Atsarginiai slapyvardžiai*: naudojamas slapyvardis ir tie, kurie bandomi, kai jis užimtas
  (paskui slapyvardis su pridėtu `_`). Palikus tuščią, slapyvardis imamas iš nustatymo *Slapyvardis*.
- *Naudotojo vardas*, *Tikrasis vardas*: tai, ką rodo `WHOIS`.
- *SASL*: prisijungimas prie tinklo tarnybų prieš jungiantis prie bet ko -- *PLAIN* su *Paskyra* (kitaip
  slapyvardžiu) ir jos slaptažodžiu arba *EXTERNAL* su kliento *Sertifikatas* (PEM failu su jo raktu, kurį pateikia
  ir TLS).
- *Serverio slaptažodis*, *SASL slaptažodis* ir *NickServ slaptažodis*: laikomi darbalaukio raktinėje, niekada
  faile. Be raktinės niekas nelaikoma, o SASL ir NickServ slaptažodžių klausiama jungiantis prie tinklo.
- *Automatiškai jungtis*: kanalai, prie kurių jungiamasi prisijungus, atskirti kableliu; `#channel key` kanalui su
  raktu.
- *Komandos*: įvedamos prisijungus, prieš jungiantis prie kanalų: `/mode me +x; /msg HostServ ON`, atskirtos `;`.
- *Identifikuotis NickServ*: prisijungus NickServ siunčiama `IDENTIFY` -- tinklui be SASL.
- *Jungtis paleidžiant*: prie tinklo jungiamasi, kai paleidžiamas Navigator (kai įjungtas nustatymas *Jungtis
  paleidžiant*).

Nutrūkęs ryšys užmezgamas iš naujo, palaukus vis ilgiau, o prie kanalų, prie kurių buvo prisijungta, jungiamasi vėl.
Serverio, tylinčio dvi minutes, klausiama, ar jis yra; jei jis tyli dar dvi minutes, jis paliekamas ir prie jo
jungiamasi iš naujo. Tai, kas siunčiama, išeina serverio tempu, todėl ilgas įklijavimas nelaikomas srautu (flood).

*Parinktys > Įrašyti darbalaukį* išlaiko kiekvieno tinklo langą ir jo korteles: įkėlus darbalaukį vėl jungiamasi ir
vėl prisijungiama prie kanalų.

## Žurnalai

Kiekvienos kortelės eilutės rašomos į `logs/NETWORK/TAB/YYYY-MM-DD.log` papildinio duomenų kataloge kaip paprastas
tekstas, po eilutę -- `12:00:05 <ada> morning all` --, kurį parodo `F3`. Kai kortelė atveriama vėl, paskutinės jos
eilutės nuskaitomos iš jos žurnalų, virš eilutės *Eilutės iš žurnalo*. *Žurnalas kiekvienai kortelei* žurnalus
išjungia.

## DCC

DCC siunčia failus ir pokalbius tiesiai tarp dviejų klientų, be serverio.

- Apie pasiūlytą failą paklausiama, nurodant jo pavadinimą ir dydį. Priimtas jis patenka į *Atsisiuntimų katalogas*
  -- kitaip į darbalaukio atsisiuntimų katalogą, kitaip į `downloads` papildinio duomenų kataloge --, kitu vardu, jei
  toks jau yra; jei ten jau yra trumpesnis to paties vardo failas, prašoma jo likusios dalies.
- `/dcc send nick file` arba *Siųsti per IRC DCC...* skydelio failo dešiniojo spustelėjimo meniu pasiūlo failą;
  `/dcc send nick` be failo klausia, kurį, pirmiausia siūlydamas failą po skydelio žymekliu.
- `/dcc chat nick` arba pasiūlytas ir priimtas pokalbis atveria kortelę pavadinimu `=nick`, kur tai, kas įvesta,
  keliauja tiesiai pašnekovui.
- *Persiuntimai* išvardija kiekvieną persiuntimą: gautą (`<-`) ar išsiųstą (`->`), kiek jo atlikta, kaip greitai
  arba kaip jis baigėsi. `Del` atšaukia esantį po žymekliu.

Už maršruto parinktuvo kitas klientas turi pasiekti šį: nustatykite *DCC prievadai* (`5000-5010`) ir nukreipkite juos
į šį kompiuterį, o *DCC adresas* -- į adresą, kurį mato išorė.

## Nustatymai

*Parinktys > Nustatymai > IRC klientas* turi numatytuosius *Slapyvardis* ir *Tikrasis vardas*, *Išėjimo žinutė*,
*Paryškinimo žodžiai* (atskirtus kableliu), kaip rodomas kiekvienos eilutės laikas (*Laiko formatas*, kaip `%H:%M`;
tuščia -- nerodyti), kiek eilučių laiko kiekviena kortelė, ir jungiklius: *Rodyti mIRC spalvas*, *Skambutis
paryškinus*, *Pranešti paryškinus*, *Žurnalas kiekvienai kortelei* ir *Jungtis paleidžiant*; taip pat DCC
*Atsisiuntimų katalogas*, *DCC prievadai* ir *DCC adresas*.
