# Bokmärken

Bokmärken är kataloger du ofta går till. `Alt+F1` öppnar listan för den vänstra panelen, `Alt+F2` för den högra
och `Alt+C` för den aktiva; de finns också som *Bokmärken vänster* och *Bokmärken höger* i menyn *Manager*.

## Listan

Varje bokmärke har en tangent, `1` till `9`, `0`, och sedan bokstäver: tryck på den, eller flytta till bokmärket
och tryck på `Enter`, så går panelen dit. Ett bokmärke vars katalog inte finns just nu är nedtonat.

![Dialogrutan Bokmärken: fyra numrerade kataloger, Länk, Papperskorg och Lägg till den här mappen](shots/bookmarks.svg)

| Tangent | Vad den gör |
|---|---|
| `Enter`, eller bokmärkets tangent | Går till katalogen |
| `F2` | Ger bokmärket en etikett, som visas i stället för dess sökväg. En tom etikett tar bort den |
| `Ctrl+Up`, `Ctrl+Down` | Flyttar bokmärket uppåt eller nedåt i listan |
| `Del` | Tar bort bokmärket |
| `Esc` | Stänger listan |

Den sista posten är *Lägg till den här mappen*, som lägger till panelens katalog som bokmärke, eller *Ta bort den
här mappen* när den redan är ett bokmärke.

Under en linje kommer de diskar som är monterade just nu och inte är bokmärken, till exempel ett USB-minne. De är
platser att gå till; de sparas inte. Listan har också en del *Länk*, med dina [sparade anslutningar](connections.md).

Borttagning frågar först. *Fråga inte igen* i frågan, eller *Ta bort bokmärke* på sidan
[Bekräftelser](settings.md#bekräftelser), stänger av frågan.

## Utan listan

`Alt+1` till `Alt+9` skickar den aktiva panelen direkt till de nio första bokmärkena. `Alt+Shift+1` till
`Alt+Shift+9` lägger till panelens katalog som bokmärke på den platsen.

## De första bokmärkena

Första gången Navigator startar lägger det till bokmärken för din hemkatalog, de av skrivbordets mappar som finns,
till exempel Dokument och Hämtningar, och katalogerna där diskar är monterade. Därefter är listan din: bokmärken du
tar bort kommer inte tillbaka.
