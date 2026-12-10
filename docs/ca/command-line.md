# Iniciar Navigator

L'ordre és `nav`:

```sh
nav [LEFT] [RIGHT] [options]
```

`LEFT` i `RIGHT` són els directoris en què s'obren els dos plafons. Amb un de sol, tots dos s'obren allà; sense cap,
tots dos s'obren al directori actual. Qualsevol dels dos pot ser l'adreça d'un lloc que no sigui el disc, com ara
`sftp://user@host/dir` o `trash:///`, o una que afegeix un [connector](plugins.md), com ara `ftp://host/`; vegeu
[Llocs que no són el disc](drives.md).

Una opció donada a la línia d'ordres val només per a aquella sessió. Preval sobre la
[configuració](settings.md) i no s'hi escriu mai de nou.

## Fitxers i llocs

| Opció | Què fa |
|---|---|
| `-e FILE`, `--edit FILE` | Obre el fitxer a l'[editor](editor.md) en començar. Podeu repetir-la per a més fitxers. Un nom que encara no existeix es crea en desar |
| `--config PATH` | Llegeix i desa la configuració en un altre fitxer que no sigui `~/.config/navigator/navigator.ini` |
| `--database PATH` | Guarda els historials i els marcadors en un altre fitxer que no sigui `~/.local/state/navigator/navigator.db` |
| `--version` | Imprimeix la versió i quina còpia de Navigator és instal·lada, i surt |

Els fitxers que hi ha al costat de `navigator.ini` -- el [menú d'usuari i les associacions de fitxers](user-menu.md), les
dreceres de teclat, les paletes -- no es mouen amb `--config`: es queden a `~/.config/navigator`.

## Colors i caràcters

| Opció | Què fa |
|---|---|
| `--theme NAME` | Usa un altre esquema de colors |
| `--list-themes` | Imprimeix els noms dels esquemes de colors i surt |
| `--palette dos` | Mostra cada color tal com el mostrava la targeta VGA de DOS Navigator, sigui quin sigui l'esquema de colors del terminal |
| `--palette terminal` | Deixa els setze colors a l'esquema de colors del propi terminal |
| `--reprogram-palette` | Fixa els setze colors del terminal als de DOS mentre Navigator s'executa, per a un terminal al qual no es poden donar colors de cap altra manera |
| `--colors DEPTH` | Quants colors mostra el terminal: `mono`, `8`, `16`, `256` o `truecolor`. `auto` es guia per `$COLORTERM` i `$TERM` |
| `--glyphs SET` | Quins caràcters dibuixa el tipus de lletra del terminal: `ascii` dibuixa els marcs amb `+` i `-`, `unicode` dibuixa caixes, `nerd` afegeix una icona al costat de cada nom de fitxer per a una Nerd Font. `auto` ho endevina |
| `--marks LOOK` | Com es veuen les caselles de selecció i els botons d'opció: `dos` és `[X]` i `(•)`, `brackets` és `[✓]` i `(●)`, `boxes` no té claudàtors |
| `--charset NAME` | El joc de caràcters d'un terminal que no és UTF-8, com ara `koi8-r`, `cp866` o `iso8859-2`. Sense l'opció s'usa el de la configuració regional |
| `--graphics HOW` | Com dibuixa una imatge el visualitzador: `kitty`, `sixel`, o `none` per mostrar-ne els bytes. Sense l'opció es pregunta al terminal |
| `--no-dim-modal` | Deixa al seu color ple el que hi ha darrere d'un quadre de diàleg, en lloc d'atenuat; `--dim-modal` ho torna a activar |

[Tecles i colors](customizing.md#colors) explica més sobre els temes.

## Idioma i direcció

| Opció | Què fa |
|---|---|
| `--language CODE` | L'idioma dels textos i missatges, com ara `lv`, `ru`, `ja` o `en`. Sense l'opció s'usa l'*Idioma* de la configuració, o si no `$LANG` |
| `--direction auto` | Emmiralla la pantalla quan l'idioma s'escriu de dreta a esquerra, com l'hebreu o l'àrab. Sense l'opció s'usa la *Direcció text* de la configuració, que comença sent aquesta |
| `--direction rtl` | Emmiralla la pantalla sigui quin sigui l'idioma, de manera que es llegeix de dreta a esquerra |
| `--direction ltr` | No emmiralla mai la pantalla |
| `--bidi app` | Navigator disposa ell mateix el text de dreta a esquerra abans d'enviar-lo. Sense l'opció es reconeix el terminal i s'escull la manera correcta |
| `--bidi words` | Cada paraula de dreta a esquerra s'envia invertida, per a un terminal com kitty que la torna a girar |

Les mateixes opcions són a la pàgina [Interfície](settings.md#interfície) de la configuració.

## Quan alguna cosa va malament

| Opció | Què fa |
|---|---|
| `--on-error dialog` | Un error inesperat mostra un quadre amb els detalls, i podeu continuar |
| `--on-error crash` | Un error inesperat tanca Navigator i n'imprimeix els detalls |

En qualsevol cas l'error s'afegeix a `errors.log`, al costat de la base de dades: a `~/.local/state/navigator`, o al
directori que indiqui `--database`. La pàgina [Sistema](settings.md#sistema) de la configuració té la mateixa opció.

## Dins de Navigator

Escriure `nav` a la línia d'ordres del mateix Navigator no n'inicia una segona còpia: diu que Navigator ja
s'executa i que `Ctrl+O` hi torna.
