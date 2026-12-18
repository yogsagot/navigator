# Webbdelning

Insticksprogrammet för webbdelning skickar filer till en telefon, en surfplatta eller en annan dator i samma nätverk,
utan kablar, moln eller appar: Navigator erbjuder filerna på en tillfällig webbsida, och den andra enheten öppnar den
genom att skanna en QR-kod.

## Dela

Välj filer (och kataloger) och välj `Verktyg > Insticksprogram > Webbdelning...`, eller *Dela på nätverket...* i
högerklicksmenyn (under *Insticksprogram*). Ett fönster öppnas med:

- en QR-kod: skanna den med telefonens kamera för att öppna sidan;
- adressen, att skriva in i en annan dators webbläsare (*Kopiera adress* lägger den i urklipp);
- hur många gånger något har laddats ner, i titeln och bredvid adressen.

Sidan listar det som delas: varje fil att ladda ner, varje katalog som en zip med det som finns i den, och, när det är
fler än en, allt som en enda zip. Stäng fönstret, eller tryck på *Sluta dela*, för att avsluta delningen; den avslutas
också när Navigator avslutas. Du kan fortsätta arbeta i Navigator medan den delar.

## Bra att veta om säkerheten

- Adressen innehåller en slumpmässig kod. En enhet utan den – eller med fel kod – får *not found*, och inget annat
  erbjuds någonsin: bara det du valde, aldrig andra filer på datorn. En länk i en delad katalog som leder ut ur den
  lämnas utanför dess zip.
- Delningen finns bara på det lokala nätverket och varar bara så länge dess fönster är öppet.
- Sidan är vanlig HTTP, inte HTTPS: vem som helst på samma nätverk som ser adressen skulle kunna hämta filerna.
  Använd den på ett nätverk du litar på (hemma, inte på ett kafés Wi-Fi).
- En brandvägg på den här datorn kan hålla andra enheter ute: tillåt porten som visas i adressen, eller ställ in en
  fast port (nedan) och tillåt den.

## Ta emot filer

Med `allow_upload` på har sidan också *Send files here* (”Skicka filer hit”): filer som skickas från telefonen hamnar i
panelens katalog, under sina egna namn (numrerade om namnet är upptaget), var och en inte större än gränsen. Av från
början.

## Inställningar

I `navigator.ini`, under `[plugin_share]`:

| Inställning | Vad den gör |
|---|---|
| `allow_upload` | Sidan tar emot filer som skickas till den (av från början) |
| `max_upload_mib` | Den största fil som kan skickas, i MiB (2048) |
| `address` | Adressen att dela på; tom, den här datorns adress på det lokala nätverket |
| `port` | Porten; 0 (från början), vilken ledig som helst |

QR-koden kräver Python-paketet `segno`; utan det visar fönstret bara adressen.
