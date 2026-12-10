# Salaus

*Tiedosto > Merkistö > Salaus* salaa ja purkaa tiedostoja GnuPG:llä (`gpg`) tai ohjelmalla `age`. Ohjelma, jota ei
ole asennettu, näkyy harmaana.

![Tiedostojen salaus -ikkuna: ohjelma, salalause tai vastaanottajien avaimet ja kaksi valintaa](shots/encryption.svg)

*Salaa* toimii merkityille tiedostoille ja kaikelle merkityn hakemiston sisällä. Jokainen tiedosto kirjoitetaan
itsensä viereen nimellä `NIMI.gpg` tai `NIMI.age`.

- *Ohjelma* on *GnuPG (gpg)* tai *age*.
- *Salaa kenelle* on *Salalause*, kirjoitettuna kahdesti, tai *Vastaanottajien avaimet*. Vastaanottajat erotetaan
  välilyönneillä: gpg:lle avaintunnisteet tai sormenjäljet, age:lle avaimet tai avaintiedostot. *Avaimet...* valitsee
  gpg:n avaimista.
- *ASCII armor* kirjoittaa salatut tiedostot tekstinä; gpg nimeää ne `NIMI.asc`.
- *Poista alkuperäiset* poistaa jokaisen tiedoston, kun sen salattu kopio on kirjoitettu.

*Pura salaus* toimii merkityille salatuille tiedostoille tai kohdistimen alla olevalle ja kirjoittaa kunkin takaisin
itsensä viereen nimellä ilman päätettä. Salalause kysytään vain, kun tiedosto tarvitsee sellaisen, ja kerran kaikille.
