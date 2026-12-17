# Cron

Das Cron-Plugin zeigt alles, was auf diesem Computer nach einem Zeitplan läuft, in einem Fenster: Ihre eigene Crontab,
die Crontabs des Systems (`/etc/crontab` und `/etc/cron.d`) und die Timer von systemd, die des Systems und Ihre eigenen.

## Das Fenster

`Extras > Plugins > Cron-Jobs und Timer...` öffnet es. Jede Zeile ist ein Job oder ein Timer, der als Nächstes
laufende zuerst:

| Spalte | Was sie zeigt |
|---|---|
| *Nächste* | Wann er als Nächstes läuft, aus dem Zeitplan berechnet (bei einem Timer so, wie systemd es sagt); `@reboot` für einen Job, der beim Systemstart läuft |
| *Zeitplan* | Der cron-Zeitplan (`*/15 * * * *`, `@daily`) oder *Timer* |
| *Benutzer* | Als wer er läuft |
| *Quelle* | `crontab` für Ihre, der Name der Systemdatei oder die Unit des Timers (*(Ihre)* für Ihre eigenen) |
| *Befehl* | Was läuft, oder der Dienst, den ein Timer startet |

Der Tooltip einer Zeile sagt, wann ein Timer zuletzt lief und in welcher Zeile welcher Datei ein Job steht. Ein Job,
der nach seinem Zeitplan nicht mehr laufen wird, ist abgeblendet. `Ctrl+R` liest alles neu ein.

## Tasten

| Taste | Wirkung |
|---|---|
| `F4`, `Enter` | *Bearb.*: Ihre Crontab oder die Systemdatei, in der der Job steht, im Editor von Navigator |
| `Ins` | *Neu*: Ihre Crontab im Editor, mit einer Zeile, die sagt, wie ein Job geschrieben wird |
| `F3` | *Protokoll*: das Journal des Dienstes eines Timers, im Betrachter verfolgt (cron schreibt die Ausgabe seiner Jobs ins Systemprotokoll oder mailt sie) |
| `F5` | *Jetzt ausführen*: Der Dienst eines Timers wird sofort gestartet; der Befehl eines cron-Jobs kommt auf die Befehlszeile, damit Sie ihn lesen und ausführen |

## Ihre Crontab bearbeiten

`F4` auf einem Ihrer Jobs (oder `Ins`) öffnet Ihre Crontab im Editor. Wenn Sie sie speichern (`F2`), wird sie mit
`crontab` installiert, und das Fenster liest sie neu ein. Lehnt cron sie ab -- ein Fehler in einem Zeitplan --, wird
gezeigt, was cron gesagt hat, und nichts ändert sich: Korrigieren Sie die Zeile und speichern Sie erneut.

Die Crontabs des Systems öffnen sich so, wie sie sind; zum Speichern braucht es root, was der Editor anbietet (*Als
root*). Ein Timer ist eine systemd-Unit: Bearbeiten Sie ihn unter `Extras > Plugins > Dienste` (`F4`).
