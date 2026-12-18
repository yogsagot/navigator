# Enkriptimi

*Skedari > Kodimi > Enkriptimi* enkripton e dekripton skedarë me GnuPG (`gpg`) ose `age`. Një program që nuk është i
instaluar është gri.

![Kutia Enkripto skedarët: programi, një fraza-kalim ose çelësat e marrësve, dhe dy opsione](shots/encryption.svg)

*Enkripto* punon mbi skedarët e shënuar, dhe gjithçka brenda një dosjeje të shënuar. Çdo skedar shkruhet pranë
vetes si `EMRI.gpg` ose `EMRI.age`.

- *Programi* është *GnuPG (gpg)* ose *age*.
- *Enkripto për* një *Fraza-kalim*, të shkruar dy herë, ose për *Çelësat e marrësve*. Marrësit ndahen me hapësira:
  ID-të ose gjurmët e çelësave për gpg, çelësa ose skedarë çelësash për age. *Çelësat* zgjedh nga çelësat e gpg.
- *ASCII armor* i shkruan skedarët e enkriptuar si tekst; gpg i emërton `EMRI.asc`.
- *Fshi origjinalet* e heq çdo skedar sapo të jetë shkruar kopja e tij e enkriptuar.

*Dekripto* punon mbi skedarët e enkriptuar të shënuar, ose atë nën kursor, dhe e shkruan secilin prapa pranë vetes
me emrin e tij pa mbarimin. Fraza-kalim kërkohet vetëm kur një skedar ka nevojë për të, dhe një herë për të gjithë.
