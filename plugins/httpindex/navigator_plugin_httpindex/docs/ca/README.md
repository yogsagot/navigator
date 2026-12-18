# Directoris HTTP

El connector Directoris HTTP obre en un plafó el llistat de directori d'un servidor web: les pàgines que Apache, nginx,
lighttpd, Caddy o `python -m http.server` fan d'un directori, com ara la rèplica d'una distribució, les baixades d'un
servidor de compilació o la carpeta compartida d'un col·lega. Els seus fitxers es llisten com els d'un directori. `F3`
en visualitza un, `F5` copia fitxers cap a fora a l'altre plafó, i `Enter` entra en un directori.

## Obrir-ne un

- `Utilitats > Enllaç > Directori HTTP...`, o *Directori HTTP...* sota *Enllaç* a la llista d'`Alt+F1`/`Alt+F2`:
  escriviu l'adreça, com ara `https://mirror.example.org/pub/`.
- A la línia d'ordres en iniciar: `nav https://mirror.example.org/pub/`.

`Alt+H` (Desconnecta) el tanca, com fa amb qualsevol enllaç.

## Què es mostra

Els noms surten dels enllaços de la pàgina: cada enllaç a alguna cosa d'aquell directori és una entrada, i un que acaba
en `/` és un directori. Els enllaços a altres llocs, els enllaços d'ordenació de la pàgina i el seu directori pare es
deixen fora. L'hora i la mida són les que mostra la pàgina. Molts servidors arrodoneixen la mida (`12K`), de manera que
les mides del plafó poden ser aproximades; la mida que s'usa en visualitzar o copiar és l'exacta del servidor.

`F3` llegeix un fitxer gran a trossos quan el servidor ho permet, de manera que un fitxer gran s'obre de seguida. Si
no, el fitxer primer es baixa sencer. No s'hi pot escriure res: copiar cap al plafó, suprimir, canviar el nom i crear
directoris apareixen en gris.

## Contrasenyes

Un servidor que demana una contrasenya necessita un usuari a l'adreça: `https://ann@files.example.org/private/`.
Navigator llavors demana la contrasenya, i *Desa a l'anell de claus* la guarda a l'anell de claus de l'escriptori.
Només s'envia a aquell servidor, i no es passa allà on el servidor redirigeix.

Preferiu les adreces `https://` per a tot el que necessiti una contrasenya: per `http://` la contrasenya viatja sense
xifrar.
