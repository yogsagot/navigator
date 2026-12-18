# Musika

Binabasa ng music plugin ang mga tag ng iyong mga kanta (MP3, FLAC, Ogg, Opus, M4A at iba pa), ipinapakita ang mga ito sa mga panel, pinapalitan ang pangalan ng mga kanta ayon sa mga ito, at ine-edit ang mga ito.

## Sa mga panel

May *Artist*, *Album*, *Pamagat*, *Track* (`3/12`) at *Haba* (`3:45`) ang box na *Ayos ng mga Column* (`Alt+K`) para sa detalyadong view, lahat naka-off sa simula. May *ayon sa album at track* ang `Alt+B` (ayos ng pagkakasunod): ayon sa artist ng album, album, disc at track, sa ayos na pagtugtog ng album.

Binabasa lang ang mga kanta habang nakikita ang isa sa mga column na ito, o habang nakaayos ayon sa album ang panel, kaya walang gastos ang isang direktoryo kung saan hindi mo ginagamit ang mga ito.

## Palitan ang pangalan ayon sa tag

Markahan ang mga kanta at piliin ang `Mga Utility > Mga plugin > Mga tag ng musika > Palitan ang pangalan ayon sa tag...` (nasa `File > Mga tool sa pangalan` din). Binubuksan nito ang kahon ng maramihang pagpapalit ng pangalan (`Alt+A`) na ang mga tag ng bawat kanta ay mga field ng mask ng pangalan, simula sa `[F:track] - [F:title]`: nagiging `01 - Hells Bells.mp3` ang `track01.mp3`. Baguhin ang mask ayon sa gusto mo:

| Field | Ano ang inilalagay nito |
|---|---|
| `[F:artist]`, `[F:albumartist]` | Ang artist, ang artist ng album |
| `[F:album]`, `[F:title]`, `[F:genre]` | Ang album, ang pamagat ng kanta, ang genre nito |
| `[F:track]`, `[F:disc]` | Ang numero ng track, dalawang digit ang lapad (`03`); ang numero ng disc |
| `[F:year]` | Ang taon |

Nagiging `_` ang `/` sa isang tag (`AC/DC`), at iniiwang walang laman ng kantang walang tag ang field na iyon. Naroon ang lahat ng ginagawa ng kahon: ang preview ng bawat bagong pangalan, ang mga pagsusuri, at ang `Ctrl+Z`.

## I-edit ang mga tag

Ipinapakita ng `Mga Utility > Mga plugin > Mga tag ng musika > I-edit ang mga tag...`, o ng *Musika: i-edit ang mga tag...* sa right-click menu ng isang kanta (sa ilalim ng *Mga Plugin*), ang pamagat, artist, album, artist ng album, taon, track, disc at genre. Kapag maraming kantang may marka, ipinapakita ng isang field ang pare-pareho sa kanilang lahat, at walang laman ito kung saan sila nagkakaiba: ang mga field lang na binago mo ang isinusulat, sa bawat kantang may marka. Kapag inalisan mo ng laman ang isang field na mayroon silang lahat, tinatanggal ang tag na iyon.

Isinusulat ang mga kanta sa isang thread, may kahon ng progreso kapag marami. Ibinabalik ng `File > I-undo` (`Ctrl+Z`) ang mga lumang tag.

Kailangan ng plugin ang Python package na `mutagen`; kung wala ito, naka-gray ang mga command at sinasabi nila iyon.
