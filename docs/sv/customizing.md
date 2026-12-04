# Tangenter och färger

## Tangentbindningar

*Alternativ > Konfiguration > Tangentbindningar* ändrar vilken tangent som gör vad. Tangenterna listas i avsnitt,
ett för varje ställe där de verkar: överallt, filhanteraren, redigeraren, visaren, dialogrutor och så vidare.

![Dialogrutan Tangentbindningar: avsnitten till vänster, kommandona i ett av dem med sina tangenter, och knapparna till höger](shots/key-bindings.svg)

Välj ett kommando och tryck på den tangent du vill ha för det.

*Spara* skriver hela uppsättningen till en fil, och *Läs in* läser in en. Navigator levereras med fyra
uppsättningar: standarduppsättningen, och uppsättningar efter WordStar, DOS Navigator 1.51 och Emacs.

Bindningarna sparas i `keybindings.ini` i konfigurationskatalogen. Tangenter som flyttar markören i listor och i
text går inte att ändra.

## Färger

*Alternativ > Färger* ändrar färgerna i det tema som används.

![Dialogrutan Färger: gruppen Filpanel vald, dess delar, förgrunds- och bakgrundsfärgerna, attributen och ett textprov](shots/colors.svg)

- *Grupp* och *Del* väljer vad som ska färgas.
- *Förgrund* och *Bakgrund* väljer bland de sexton färgerna; raderna bredvid dem tar vilken färg som helst, som ett
  namn eller som `#rrggbb`.
- De fem rutorna ställer in fet, dämpad, kursiv, understruken och omvänd. En ruta som visar `?` lämnar attributet
  som delen ärver det.

Skärmen följer med medan du ändrar. *OK* behåller ändringarna för det här temat; *Avbryt* återställer allt.

*Spara palett* sparar färgerna som ett eget tema, som `--theme` och *Läs in palett* sedan hittar. *Läs in palett*
tar färgerna från ett annat tema.

Starta Navigator med `--theme NAME` för att använda ett annat tema; `--list-themes` visar deras namn.
