# Mærkater

Mærkatpluginet lader dig sætte mærkater med dine egne ord ("arbejde", "fakturaer", "skal læses") på filer og mapper og
finde dem igen efter mærkat. Mærkaterne er dem, KDE's Dolphin bruger: de gemmes sammen med hver fil i dens udvidede
attribut `user.xdg.tags`, så en mærkat sat i Navigator vises i Dolphin og omvendt, og de følger med filen, når den
kopieres eller flyttes på samme slags disk.

## Se mærkater

- Et navn med mærkater har et `•` efter sig i panelerne.
- Boksen *Kolonneopsætning* (`Alt+K`) har en kolonne *Mærkater* til den detaljerede visning, slået fra til at begynde
  med, som viser hver fils mærkater.
- `Alt+B` (sorteringsrækkefølge) har *efter mærkater*: filer med mærkater først, grupperet efter deres mærkater, filer
  uden til sidst.

## Sæt mærkater

Markér filerne (eller sæt markøren på én), og vælg `Værktøjer > Plugins > Mærkater > Sæt mærkater...` eller
*Mærkater...* i panelets højrekliksmenu (under *Plugins*). Boksen viser de mærkater, som filerne alle har til fælles,
adskilt af kommaer. Ret dem, og tryk på `Enter`:

- en mærkat, du tilføjer, sættes på hver markeret fil;
- en mærkat, du fjerner, tages af hver markeret fil;
- hver fils øvrige mærkater bliver ikke rørt.

Rydder du linjen, tages de fælles mærkater af. En mærkat kan ikke indeholde et komma.

Mærkater skrives på samme måde som filattributter (`Alt+E`), så et plugin, der beskytter dine filer, kan afvise det,
og *Som root* tilbydes, hvor du mangler rettigheder. `Fil > Fortryd` (`Ctrl+Z`) sætter mærkaterne tilbage, som de var.

## Find efter mærkat

`Værktøjer > Plugins > Mærkater > Find efter mærkat...` beder om en mærkat og viser alle filer og mapper under panelets
mappe, der har den, uanset store og små bogstaver (`Red` finder `red`). Listen er en søgeliste: arbejd med filerne som
i ethvert panel, og `..` fører dig tilbage.

## Hvor mærkater virker

Kun på filer på denne computers disk, og kun hvor filsystemet gemmer udvidede attributter. Linux' almindelige
filsystemer gør det (ext4, Btrfs, XFS og tmpfs på nyere kerner); FAT- og exFAT-drev gør ikke, og det gør visse
netværksdelinger heller ikke. En fil dér har simpelthen ingen mærkater. Arkiver og fjernpaneler har heller ingen.
