# Seyflar

Seyflar plagini shifrlangan seyflarni panelda ochadi: siz parolni berasiz, panel esa ichidagi fayllarni shifri ochilgan holda koʻrsatadi, ular bilan istalgan jild kabi ishlash mumkin. Seyfni qulflash uni yana yopadi.

| Turi | Seyf nima | Nima kerak |
|---|---|---|
| gocryptfs | `gocryptfs.conf` saqlanadigan jild | `gocryptfs` va FUSE |
| CryFS | `cryfs.config` saqlanadigan jild | `cryfs` va FUSE |
| VeraCrypt | Hajm fayli, `.hc` (yoki TrueCrypt ning `.tc` fayli) | `veracrypt` va ulashga ruxsat (u buni sudo orqali soʻraydi) |

Dasturi oʻrnatilmagan tur nimani oʻrnatish kerakligini aytadi.

## Ochish

- Seyfning `gocryptfs.conf` yoki `cryfs.config` faylida yoki VeraCrypt hajmida `Enter`.
- `Disk > Plaginlar > Shifrlangan seyflar > Seyfni ochish...`: kursor ostidagi seyf yoki panel turgan seyf jildi.
- Seyfning oʻng tugma menyusidagi (*Plaginlar* ostida) *Seyfni ochish...*.

Parol oynada soʻraladi (notoʻgʻri boʻlsa, yana) va vositaga maxfiy tarzda uzatiladi: u boshqa foydalanuvchilar koʻra oladigan buyruq satrida hech qachon koʻrinmaydi. Seyf Navigator ning shaxsiy jildida ochiladi va panel u yerga oʻtadi. Ochiq seyflar `Alt+F1`/`Alt+F2` oynasida roʻyxat qilinadi.

## Qulflash

`Disk > Plaginlar > Shifrlangan seyflar > Seyfni qulflash` panel turgan seyfni qulflaydi (yoki bir nechtasi ochiq boʻlsa, qaysi birini soʻraydi), *Hammasini qulflash* esa hammasini qulflaydi. Uning ichidagi har bir panel avval seyf joylashgan jildga qaytadi, shuning uchun uni hech narsa ochiq ushlab turmaydi; bir lahza hali band boʻlgan seyf yana urinib koʻriladi.

Navigator yopilganda u ochgan seyflar qulflanadi. Odatdagidek tugamagan seans ochiq qoldirgan seyf keyingi ishga tushishda tartibga keltiriladi.

## Sozlamalar

`navigator.ini` ichida, `[plugin_vaults]` ostida:

| Sozlama | Nima qiladi |
|---|---|
| `enter_opens_vault` | Seyfning konfiguratsiya faylida yoki hajmida `Enter` seyfni ochadi (boshida yoqiq); oʻchiq boʻlsa, `Enter` uni istalgan fayl kabi ochadi |
| `lock_on_exit` | Navigator yopilganda ochiq seyflarni qulflash (boshida yoqiq) |
