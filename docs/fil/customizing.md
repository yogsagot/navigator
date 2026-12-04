# Mga key at kulay

## Mga key binding

Binabago ng *Mga opsyon > Configuration > Mga key binding* kung aling key ang gumagawa ng ano. Nakalista ang mga key sa mga seksyon, isa para sa bawat lugar na pinagagana ng mga ito: kahit saan, ang file manager, ang editor, ang viewer, mga dialog at iba pa.

![Ang box na Key Bindings: ang mga seksyon sa kaliwa, ang mga utos ng isa kasama ang mga key nito, at ang mga button sa kanan](shots/key-bindings.svg)

Pumili ng utos at pindutin ang key na gusto mo para dito.

Isinusulat ng *I-save* ang buong set sa isang file, at binabasa ng *I-load* ang isa. May apat na set ang Navigator: ang default nito, at mga set na hango sa WordStar, DOS Navigator 1.51 at Emacs.

Pinananatili ang mga binding sa `keybindings.ini` sa configuration directory. Nakapirmi ang mga key na naglilipat ng cursor sa mga listahan at sa teksto.

## Mga kulay

Binabago ng *Mga opsyon > Mga kulay* ang mga kulay ng temang ginagamit.

![Ang box na Colors: napili ang grupong File Panel, ang mga item nito, ang mga kulay ng foreground at background, ang mga attribute at isang sample ng teksto](shots/colors.svg)

- Pinipili ng *Grupo* at *Item* kung ano ang kukulayan.
- Pumipili ang *Harapan* at *Likuran* mula sa labing-anim na kulay; tumatanggap ang mga linya sa tabi ng mga ito ng anumang kulay, bilang pangalan o bilang `#rrggbb`.
- Itinatakda ng limang box ang bold, dim, italic, underline at reverse. Ang box na nagpapakita ng `?` ay iniiwan ang attribute ayon sa minamana ng item.

Sumusunod ang screen habang nagbabago ka. Pinananatili ng *OK* ang mga pagbabago para sa temang ito; ibinabalik ng *Kansela* ang lahat.

Sine-save ng *I-save ang palette* ang mga kulay bilang sarili mong tema, na mahahanap ng `--theme` at ng *I-load ang palette*. Kinukuha ng *I-load ang palette* ang mga kulay ng ibang tema.

Para gumamit ng ibang tema, simulan ang Navigator gamit ang `--theme NAME`; pinangangalanan ng `--list-themes` ang mga ito.
