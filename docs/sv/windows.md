# Fönster

Filhanterare, visare, redigerare och verktyg öppnas var och en i ett eget fönster på skrivbordet. Menyn *Fönster*
ordnar dem.

## Arbeta med fönster

| Tangent | Vad den gör |
|---|---|
| `F9` | Går till nästa fönster |
| `Shift+F9` | Går till föregående fönster |
| `Alt+0` | Listar fönstren |
| `Alt+Z` | Förstorar fönstret till hela skrivbordet, och tillbaka |
| `Ctrl+F5` | Flyttar fönstret med pilarna, eller ändrar dess storlek med `Shift` och pilarna; `Enter` behåller det, `Esc` sätter tillbaka det |
| `Ctrl+F4` | Stänger fönstret |

*Fönster > Sida vid sida* och *Överlappande* ordnar alla fönster på en gång, och *Stäng alla* stänger dem alla. Med
musen drar du ett fönster i dess överkant, ändrar storleken i dess nedre högra hörn och klickar på ett fönster för
att ta fram det.

Varje fönster har ett nummer, som visas i fönsterlistan.

## Två vyer av samma text

*Fönster > Ny vy*, eller *Editor > Fil > Ny vy*, öppnar ett andra fönster på texten i den redigerare som ligger
överst. Båda visar samma text: det du skriver i det ena syns i det andra, och de delar en ångrahistorik och en
sparning. Vart och ett har sin egen markör, rullning och sitt eget block, så att du kan arbeta på två ställen i en
lång fil samtidigt.

## Åtgärder i bakgrunden

En kopiering, en flytt eller en radering kan skickas till bakgrunden med *Bakgrund* i dess förloppsruta. En
procentsats på menyraden visar då hur långt den har kommit, och ett `?` att den väntar på ett svar. *Fönster >
Bakgrundsåtgärd*, eller ett klick på procentsatsen, tar fram förloppsrutan igen; när mer än en åtgärd körs listas
de först, den äldsta först, med markören på en som väntar på ett svar.

## Spara skrivbordet

*Alternativ > Spara skrivbordet* sparar de fönster som är öppna: varje filhanterare med sina panelers kataloger,
vyer och sortering, varje redigerare på sin fil och plats, varje visare på sin fil och plats, varje tabell på sin
post, trädfönstret, fönstret Volymer, kalkylatorn, kalendern och var varje fönster står. *Alternativ > Läs in
skrivbordet* stänger de fönster som är öppna nu och sätter tillbaka de sparade; den aktiva panelen stannar i den
katalog den är i nu, om inte *Behåll katalog* är ikryssad på sidan [Start](settings.md#start) i inställningarna.
När *Spara skrivbordet automatiskt* är ikryssad där sparas skrivbordet när du avslutar och sätts tillbaka vid nästa
start; kataloger som anges på [kommandoraden](command-line.md) går före de sparade.

## Fönsterlista

`Alt+0`, eller *Fönster > Lista*, listar de öppna fönstren, det översta först.

![Dialogrutan Fönsterhanterare med fyra fönster: en redigerare, en visare, kalkylatorn och filhanteraren](shots/window-list.svg)

- *OK*, eller `Enter`, går till fönstret under markören.
- En siffra går direkt till fönstret med det numret.
- *Stäng* stänger fönstret under markören. Listan förblir öppen, så att du kan stänga flera.
- *Avbryt* lämnar allt som det är.

## Kommandopalett

`Alt+Shift+P`, eller *Kommandopalett* i menyn `≡`, listar alla kommandon som gäller där du är: menyernas
alternativ, bland dem det aktiva fönstrets egna, och de kommandon som bara en tangent kör. Vart och ett visas med
sin tangent, och ett som inte kan köras just nu är nedtonat.

![Kommandopaletten med 'copy' inskrivet och de tre kommandon som matchar](shots/command-palette.svg)

Skriv några bokstäver ur ett kommando, i ordning, för att begränsa listan. `Enter` kör kommandot under markören,
och `Esc` stänger listan.
