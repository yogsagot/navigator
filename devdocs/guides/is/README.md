<!-- source: 224a1c60d88c -->
# Forritunarleiðarvísar

Í hverjum leiðarvísi er lítið af texta og mikið af kóða. Lestu þá í röð í fyrsta sinn: hver byggir á þeim sem á undan
koma. Nöfn tengjast í [uppflettirit forritasafnsins](../../reference/README.md).

## navkit: kjarni forritsins

1. [Yfirlit](01-overview.md) -- lögin þrjú, gagnageymslan, fyrsta forritið
2. [Atburðalykkjan](02-event-loop.md) -- ein asyncio-lykkja, runur, áhrifaföll, rammar, verk og þræðir
3. [Viðmótshlutar](03-widgets.md) -- rúmfræði, teikning, fókus, inntak, tré viðmótshlutanna og lífsferill þess
4. [Hvarfgjörn gildi](04-reactive.md) -- `reactive`, `computed`, `effect` og bindingar
5. [Atburðir, skipanir og lyklar](05-events-commands-keys.md) -- að senda atburði, skipanir, lyklatöflur,
   lyklastikan
6. [Stílblöð](06-stylesheets.md) -- `.nss`, keðjuvirknin, hlutar og stíleiginleikar

## navml: ívaf og forritasafn viðmótshluta

7. [Málið `.nml`](07-nml-syntax.md) -- skjal frá upphafi til enda
8. [Íhlutir](08-components.md) -- ívafshelmingur og Python-helmingur, `navml build`, íblöndunarklasar
9. [Svargluggar og stýringar](09-dialogs-and-controls.md) -- að smíða svarglugga, keyra hann og lesa svarið
10. [Gluggar og valmyndir](10-windows-and-menus.md) -- skjáborðið, gluggar, valmyndastikan, samhengisvalmyndir
11. [Viðmótshlutar úr Python](11-widgets-from-python.md) -- að búa til, breyta, binda, fjarlægja og loka í kóða
12. [Gagnagrunnurinn](12-database.md) -- líkön, fyrirspurnir og líkanaskjöl
13. [Þýðingar og texti frá hægri til vinstri](13-i18n.md) -- `tr`, þýðingaskrár, að teikna texta á bidi-öruggan
    hátt

Í [sýningarsal viðmótshluta](widgets/README.md) er síða fyrir hvern sameiginlegan viðmótshluta: mynd, ívafið, það
sama í Python, eiginleikar hans og lyklar.

## Navigator: skráastjórinn

14. [Navigator að innan](14-navigator-app.md) -- forritið, spjöld, skipanir, stillingar, skráaaðgerðir, drif
15. [Að skrifa viðbót](15-plugins.md) -- viðbót frá `plugin.toml` til skráðrar skipunar
16. [Prófanir](16-testing.md) -- að keyra forrit skjálaust (headless) og staðhæfa um það
17. [Að útvíkka ritilinn og skoðarann](17-editor-extensions.md) -- útvíkkanir ritilsins og merki þeirra, skipanir á
    ritlinum, svæði við hlið textans, birting eins og F3 gerir
