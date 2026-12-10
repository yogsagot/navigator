# Versleuteling

*Bestand > Codering > Versleuteling* versleutelt en ontsleutelt bestanden met GnuPG (`gpg`) of `age`. Een programma
dat niet is geïnstalleerd, is grijs.

![Het venster Bestanden versleutelen: het programma, een wachtzin of de sleutels van ontvangers, en twee opties](shots/encryption.svg)

*Versleutelen* werkt op de gemarkeerde bestanden, en op alles in een gemarkeerde map. Elk bestand wordt naast
zichzelf geschreven als `NAME.gpg` of `NAME.age`.

- *Programma* is *GnuPG (gpg)* of *age*.
- *Voor* een *Wachtzin*, twee keer getypt, of voor *Sleutels van ontvangers*. Ontvangers worden gescheiden door
  spaties: sleutel-ID's of vingerafdrukken voor gpg, sleutels of sleutelbestanden voor age. *Sleutels* kiest uit de
  sleutels van gpg.
- *ASCII-armor* schrijft de versleutelde bestanden als tekst; gpg noemt ze `NAME.asc`.
- *Originelen wissen* verwijdert elk bestand zodra zijn versleutelde kopie is geschreven.

*Ontsleutelen* werkt op de gemarkeerde versleutelde bestanden, of op het bestand onder de cursor, en schrijft elk
terug naast zichzelf onder zijn naam zonder de uitgang. Om een wachtzin wordt alleen gevraagd als een bestand er een
nodig heeft, en één keer voor allemaal.
