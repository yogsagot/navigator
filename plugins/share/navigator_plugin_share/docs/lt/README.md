# Bendrinimas žiniatinklyje

Bendrinimo žiniatinklyje papildinys siunčia failus į telefoną, planšetę ar kitą kompiuterį tame pačiame tinkle, be
laidų, debesies ar programėlių: Navigator pateikia failus laikiname tinklalapyje, o kitas įrenginys jį atidaro
nuskaitęs QR kodą.

## Bendrinimas

Pažymėkite failus (ir katalogus) ir pasirinkite `Įrankiai > Papildiniai > Bendrinimas žiniatinklyje...` arba
*Bendrinti tinkle...* kontekstiniame meniu (skyriuje *Papildiniai*). Atsidaro langas, kuriame yra:

- QR kodas: nuskaitykite jį telefono kamera, kad atsidarytų puslapis;
- adresas, kurį galima įvesti kito kompiuterio naršyklėje (*Kopijuoti adresą* įdeda jį į iškarpinę);
- kiek kartų kas nors buvo atsisiųsta, pavadinime ir šalia adreso.

Puslapyje išvardyta, kas bendrinama: kiekvienas failas atsisiuntimui, kiekvienas katalogas kaip jo turinio zip, o kai
jų daugiau nei vienas, ir viskas kaip vienas zip. Uždarykite langą arba paspauskite *Nutraukti*, kad baigtumėte
bendrinimą; jis baigiasi ir tada, kai Navigator baigia darbą. Kol bendrinama, galite toliau dirbti su Navigator.

## Ką verta žinoti apie saugumą

- Adrese yra atsitiktinis kodas. Įrenginys be jo – arba su neteisingu – gauna *not found*, ir niekas kita niekada
  nepateikiama: tik tai, ką pažymėjote, niekada kiti kompiuterio failai. Nuoroda bendrinamame kataloge, vedanti už jo
  ribų, į jo zip neįtraukiama.
- Bendrinama tik vietiniame tinkle ir tik tol, kol atidarytas jo langas.
- Puslapis yra paprastas HTTP, ne HTTPS: bet kas tame pačiame tinkle, pamatęs adresą, galėtų parsisiųsti failus.
  Naudokite tinkle, kuriuo pasitikite (namuose, ne kavinės Wi-Fi).
- Šio kompiuterio užkarda gali neįleisti kitų įrenginių: leiskite adrese rodomą prievadą arba nustatykite pastovų
  prievadą (žr. toliau) ir leiskite jį.

## Failų gavimas

Kai `allow_upload` įjungtas, puslapyje yra ir *Send files here* (siųskite failus čia): iš telefono atsiųsti failai
patenka į skydelio katalogą savo vardais (sunumeruoti, jei vardas užimtas), kiekvienas ne didesnis už ribą. Iš pradžių
išjungta.

## Nustatymai

Faile `navigator.ini`, skyriuje `[plugin_share]`:

| Nustatymas | Ką daro |
|---|---|
| `allow_upload` | Puslapis priima jam siunčiamus failus (iš pradžių išjungtas) |
| `max_upload_mib` | Didžiausias failas, kurį galima atsiųsti, MiB (2048) |
| `address` | Adresas, kuriuo bendrinama; tuščias – šio kompiuterio adresas vietiniame tinkle |
| `port` | Prievadas; 0 (iš pradžių) – bet kuris laisvas |

QR kodui reikia Python paketo `segno`; be jo lange rodomas tik adresas.
