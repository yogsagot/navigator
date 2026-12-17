# Cron

Shtojca cron shfaq në një dritare të vetme gjithçka që ekzekutohet sipas një orari në këtë kompjuter: crontab-in tuaj,
crontab-et e sistemit (`/etc/crontab` dhe `/etc/cron.d`) dhe kohëmatësit e systemd, ata të sistemit dhe tuajit.

## Dritarja

E hap `Mjetet > Shtojcat > Punë cron dhe kohëmatës...`. Çdo rresht është një punë ose një kohëmatës, në krye ai që do
të ekzekutohet i pari:

| Kolona | Çfarë shfaq |
|---|---|
| *Tjetër* | Kur ekzekutohet herën tjetër, e llogaritur nga orari (për një kohëmatës, siç thotë systemd); `@reboot` për një punë që ekzekutohet në nisje të sistemit |
| *Orari* | Orari cron (`*/15 * * * *`, `@daily`), ose *kohëmatës* |
| *Përdorues* | Si cili përdorues ekzekutohet |
| *Nga* | `crontab` për tuajat, emri i skedarit të sistemit, ose njësia e kohëmatësit (*(juaji)* për tuajat) |
| *Komanda* | Çfarë ekzekutohet, ose shërbimi që nis një kohëmatës |

Ndihmëza e një rreshti tregon kur u ekzekutua për herë të fundit një kohëmatës, dhe në cilin rresht të cilit skedar
ndodhet një punë. Një punë që nuk do të ekzekutohet më sipas orarit të saj shfaqet e zbehur. `Ctrl+R` i lexon të gjitha
përsëri.

## Tastet

| Tasti | Çfarë bën |
|---|---|
| `F4`, `Enter` | *Redakto*: crontab-in tuaj, ose skedarin e sistemit ku ndodhet puna, në redaktuesin e Navigator |
| `Ins` | *E re*: crontab-in tuaj në redaktues, me një rresht që tregon si shkruhet një punë |
| `F3` | *Regjistri*: regjistrin e shërbimit të një kohëmatësi, të ndjekur në shikues (cron e shkruan daljen e punëve të tij në regjistrin e sistemit, ose e dërgon me postë) |
| `F5` | *Ekzekuto tani*: shërbimi i një kohëmatësi niset tani; komanda e një pune cron vendoset në rreshtin e komandave që ta lexoni dhe ta ekzekutoni |

## Redaktimi i crontab-it tuaj

`F4` mbi një nga punët tuaja (ose `Ins`) hap crontab-in tuaj në redaktues. Kur e ruani (`F2`), ai instalohet me
`crontab`, dhe dritarja e lexon përsëri. Nëse cron e refuzon -- një gabim në një orar --, shfaqet ajo që tha cron dhe
asgjë nuk ndryshon: ndreqni rreshtin dhe ruajeni përsëri.

Crontab-et e sistemit hapen ashtu siç janë; ruajtja e tyre kërkon root, që redaktuesi e ofron (*Si root*). Një
kohëmatës është një njësi systemd: redaktojeni te `Mjetet > Shtojcat > Shërbimet` (`F4`).
