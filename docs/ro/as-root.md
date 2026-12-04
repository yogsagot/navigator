# Lucrul ca root

Când un pas pe discul dumneavoastră este refuzat pentru că nu aveți permisiunea, Navigator îl poate face din nou ca
root. Vă cere parola prin `sudo` sau îl lasă pe `pkexec` s-o ceară. Parola nu este păstrată, dar accesul root rămâne
deschis câteva minute după ultimul pas și se închide când Navigator se termină.

## Întrebarea Ca root

Când copierea, mutarea, ștergerea, redenumirea, crearea unui director sau a unei legături, schimbarea atributelor,
salvarea în editor sau citirea unui fișier este refuzată, mesajul oferă *Ca root*: lângă *Omitere* și *Anulare* când
mai sunt fișiere cu care se poate continua, ca la copiere sau ștergere, și doar lângă *Anulare* în rest. Alegeți-l,
dați parola, iar pasul este făcut din nou ca root -- la fel și fiecare pas următor al aceleiași operații, fără să mai
întrebe.

Intrarea într-un director pe care nu aveți voie să-l citiți pune aceeași întrebare. Odată ce ați răspuns, panoul
listează directorul ca root: calea lui apare ca `root:///path`, iar copierea, ștergerea, vizualizarea, editarea și
celelalte funcționează acolo ca oriunde altundeva. Comenzile care ar rula ca dumneavoastră și nu ca root, cum ar fi
*În panou* și *Afișare legături fizice*, sunt estompate acolo. Urcarea într-un director pe care aveți voie să-l citiți
readuce panoul pe disc.

## Accesul root

*Utilitare > Deschidere acces root* cere parola o dată și păstrează accesul root deschis: până când este închis, un
director pe care nu aveți voie să-l citiți se deschide ca root fără să întrebe, iar [consola](console.md) rulează un
shell root care urmărește panoul. Cât timp este deschis, *ROOT* apare pe bara de meniu lângă ceas, iar pe bara de
taste când bara de meniu este ascunsă sau când se vede consola.

*Utilitare > Închidere acces root* -- același element, redenumit cât timp accesul root este deschis -- sau un clic pe
*ROOT* îl închide: panourile care navigau ca root revin pe disc, iar consola revine la propriul dumneavoastră shell.

Accesul root se închide și singur după ce nu a fost folosit o vreme, și întotdeauna când Navigator se termină.

## Setări

Pe pagina [Sistem](settings.md#sistem) a setărilor:

- *Acces root* alege cum se devine root: *Auto* folosește `sudo`, altfel `pkexec`; *sudo* și *pkexec* îl folosesc pe
  acela; *Niciodată* îl dezactivează. Cu *Niciodată*, sau fără niciunul dintre programe instalat, nimic nu oferă *Ca
  root*.
- *Root deschis în repaus* este numărul de minute cât accesul root rămâne deschis după ultimul pas. Cu `0` se
  închide de îndată ce se termină fiecare operație.

Dacă Navigator rulează deja ca root, nu se oferă nimic: fiecare pas este al lui root.
