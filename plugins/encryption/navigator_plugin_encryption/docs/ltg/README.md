# Šifriešona

*Fails > Kodiešona > Kriptografeja* šifrej i atšifrej failus ar GnuPG (`gpg`) voi `age`. Programa, kas nav īinstaleita,
ir pelēka.

![Failu šifriešonys lūgs: programa, parolis fraze voi dabuotuoju atslāgys i divi īstatejumi](shots/encryption.svg)

*Šifrēt* dorbojās ar atzeimātajim failim i vysu, kas ir atzeimātā direktorejā. Kotrs fails tiek īraksteits blokus sev
kai `NAME.gpg` voi `NAME.age`.

- *Programa* ir *GnuPG (gpg)* voi *age*.
- *Šifrēt ar* *Parolis fraze*, kuru īraksta divreiz, voi *Dabuotuoju atslāgys*. Dabuotuoji tiek atdaleiti ar tukšumim:
  gpg atslāgu ID voi pirkstu nūspīdumi, age atslāgys voi atslāgu failus. *Atslāgys...* izavielej nu gpg atslāgom.
- *ASCII teksts* raksta šifrātūs failus kai tekstu; gpg dūd jīm vuordu `NAME.asc`.
- *Dzēst originalus* nūjam kotru failu, kod juo šifrātuo kopeja ir īraksteita.

*Atšifrēt* dorbojās ar atzeimātajim šifrātajim failim voi ar failu zam kursora i raksta kotru atpakaļ blokus sev ar
vuordu bez golotnis. Paroli vaicoj tik tod, ka failam tuos vajag, i vīnu reizi vysim.
