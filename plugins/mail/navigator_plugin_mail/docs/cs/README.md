# Pošta

Zásuvný modul mail otevírá poštovní soubory tak, jak Navigator otevírá zip: `Enter` na `.eml` (jedna zpráva) nebo
`.mbox` (schránka s mnoha zprávami) vstoupí dovnitř. Obsah si prohlédnete klávesou `F3` a přílohy zkopírujete ven do
druhého panelu klávesou `F5`. Uvnitř nelze nic změnit.

## Co je uvnitř

`.mbox` obsahuje pro každou zprávu jeden adresář, očíslovaný v pořadí, v jakém jsou zprávy v souboru, s datem a
předmětem: `12 2026-12-01 Faktura za listopad`. `.eml` obsahuje tytéž soubory přímo.

| Soubor | Co to je |
|---|---|
| `message.txt` | Od koho a komu zpráva je, datum a předmět, pak text zprávy |
| `message.html` | Verze zprávy v HTML, pokud ji má (`F3` ji ukáže vykreslenou) |
| `message.eml` | Zpráva tak, jak je v souboru, i se všemi hlavičkami |
| Každá příloha | Pod svým vlastním názvem. Dvě přílohy se stejným názvem se očíslují (`data (2).csv`); příloha bez názvu se jmenuje `attachment-N` |
| Přeposlaná zpráva | Jako `Subject.eml`, do níž `Enter` zase vstoupí |

## Jiné poštovní soubory

Poštovní soubor bez jedné z těchto přípon – `Inbox` Thunderbirdu, jednotlivý soubor z Maildiru – se otevře klávesou
`Ctrl+PgDn` (`Soubor > Archiv > Otevřít archiv`) na něm.

Velká schránka se přečte jednou při otevření, pod oknem, které `Esc` zastaví.

## Nastavení

`[plugin_mail] enter_opens_mail` v `navigator.ini` (zpočátku zapnuto): je-li vypnuto, `Enter` na `.eml` nebo `.mbox`
jej otevře jako každý jiný soubor, ve vašem poštovním programu; `Ctrl+PgDn` stále vstoupí dovnitř. Změna platí od
příštího spuštění.
