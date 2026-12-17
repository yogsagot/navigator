# Rezerves kopijas

Rezerves kopiju spraudnis atver panelī [restic](https://restic.net) un [BorgBackup](https://www.borgbackup.org)
repozitorijus. Repozitorija momentuzņēmumi ir redzami kā direktorijas, un katrā no tām ir tas, ko momentuzņēmums
saglabāja. `F3` parāda failu tādu, kāds tas bija toreiz, un `F5` kopē failus un direktorijas uz otru paneli: varat
atjaunot tieši to, kas vajadzīgs, neatjaunojot visu momentuzņēmumu. Repozitorijā šeit neko nevar mainīt.

Spraudnis pats palaiž `restic` vai `borg`, tāpēc tam, ko lietojat, jābūt instalētam. Ja komandas nav, tās izvēlnes
ieraksts ir pelēks un pasaka, kas jāinstalē.

## Repozitorija atvēršana

- `Rīki > Savienojumi > restic repozitorijs...` vai `borg repozitorijs...`, vai tie paši ieraksti daļā *Savienojumi*
  lodziņā `Alt+F1`/`Alt+F2`. Ierakstiet repozitoriju tā, kā to norādītu rīkam: direktoriju, piemēram, `/srv/backup`,
  vai attālu repozitoriju, piemēram, `sftp:ann@nas:/srv/restic`, `s3:s3.amazonaws.com/bucket` vai
  `ssh://ann@nas/./borg`.
- Uz repozitorija direktorijas panelī labā klikšķa izvēlnē *Spraudņi > Atvērt kā rezerves kopiju repozitoriju*.

`Alt+H` (Atvienot) to aizver, tāpat kā jebkuru savienojumu.

## Kas tiek rādīts

| Kur | Kas |
|---|---|
| Saknē | restic: katrs momentuzņēmums, nosaukts pēc tā uzņemšanas laika un īsā id (`2026-12-08_101500_ab12cd34`). borg: katrs arhīvs ar savu nosaukumu |
| Momentuzņēmumā | Tā saglabātie faili un direktorijas ar izmēriem, laikiem un atļaujām; saites rāda, uz kurieni tās norādīja |

restic saraksta vienu direktoriju vienlaikus, tāpēc pat milzīgs momentuzņēmums atveras ātri. borg arhīvu var nolasīt
tikai visu uzreiz, tāpēc pirmais solis borg arhīvā nolasa visus tā failu nosaukumus (vienreiz: saraksts tiek
paturēts). Liels arhīvs var prasīt kādu laiku.

`F3` vispirms ienes visu failu, jo neviens no rīkiem nevar nolasīt faila daļu.

## Paroles

Ja repozitorijs ir šifrēts, Navigator prasa tā paroli (borg to sauc par ieejas frāzi), un *Saglabāt atslēgu saišķī*
to patur darbvirsmas atslēgu saišķī. Rīkam tā tiek nodota caur vidi (`RESTIC_PASSWORD`, `BORG_PASSPHRASE`), nekad ne
komandrindā, ko varētu redzēt citas programmas.

Ja jūsu vide jau dod rīkam paroli (`RESTIC_PASSWORD_FILE`, `RESTIC_PASSWORD_COMMAND`, `BORG_PASSCOMMAND` un tamlīdzīgi),
nekas netiek prasīts.

Spraudnis lasa restic repozitorijus, tos nebloķējot (`--no-lock`), tāpēc tas var pārlūkot, kamēr notiek rezerves
kopēšana. borg gadījumā tiek lietota 1.x komandrinda.
