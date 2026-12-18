# Sdílení přes web

Zásuvný modul Sdílení přes web posílá soubory do telefonu, tabletu nebo jiného počítače ve stejné síti, bez kabelů,
cloudu či aplikací: Navigator nabídne soubory na dočasné webové stránce a druhé zařízení ji otevře naskenováním QR kódu.

## Sdílení

Vyberte soubory (a adresáře) a zvolte `Nástroje > Zásuvné moduly > Sdílení přes web...`, nebo *Sdílet v síti...* v
místní nabídce (pravé tlačítko myši, pod *Zásuvné moduly*). Otevře se okno, v němž je:

- QR kód: naskenujte ho fotoaparátem telefonu a stránka se otevře;
- adresa, kterou lze napsat do prohlížeče jiného počítače (*Kopírovat adresu* ji vloží do schránky);
- kolikrát už bylo něco staženo, v titulku a vedle adresy.

Stránka uvádí, co je sdíleno: každý soubor ke stažení, každý adresář jako zip s jeho obsahem a, je-li položek víc,
všechno dohromady jako jeden zip. Sdílení ukončíte zavřením okna nebo tlačítkem *Ukončit*; skončí také, když se
Navigator ukončí. Během sdílení můžete v Navigatoru dál pracovat.

## Co je dobré vědět o bezpečnosti

- Adresa obsahuje náhodný kód. Zařízení bez něj – nebo se špatným – dostane *not found* a nic jiného se nikdy
  nenabízí: jen to, co jste vybrali, nikdy jiné soubory počítače. Odkaz ve sdíleném adresáři, který vede ven z něj, se
  do jeho zipu nedostane.
- Sdílení platí jen v místní síti a trvá jen po dobu, kdy je jeho okno otevřené.
- Stránka je obyčejné HTTP, ne HTTPS: kdokoli ve stejné síti, kdo adresu uvidí, by si soubory mohl stáhnout. Používejte
  ji v síti, které důvěřujete (doma, ne na Wi-Fi v kavárně).
- Firewall na tomto počítači může ostatní zařízení nepustit dovnitř: povolte port uvedený v adrese, nebo nastavte pevný
  port (viz níže) a povolte ten.

## Přijímání souborů

Když je zapnuto `allow_upload`, má stránka také *Send files here* (pošlete soubory sem): soubory poslané z telefonu
skončí v adresáři panelu pod svými vlastními názvy (očíslované, je-li název obsazený), každý nejvýš tak velký, jak
dovoluje limit. Zpočátku vypnuto.

## Nastavení

V `navigator.ini`, v sekci `[plugin_share]`:

| Nastavení | Co dělá |
|---|---|
| `allow_upload` | Stránka přijímá soubory, které se na ni pošlou (zpočátku vypnuto) |
| `max_upload_mib` | Největší soubor, který lze poslat, v MiB (2048) |
| `address` | Adresa, na které se sdílí; prázdná: adresa tohoto počítače v místní síti |
| `port` | Port; 0 (zpočátku): libovolný volný |

QR kód potřebuje balíček Pythonu `segno`; bez něj okno ukazuje jen adresu.
