# Root kimi işləmə

Diskinizdə bir addım icazəniz olmadığı üçün rədd edildikdə, Navigator onu root kimi yenidən edə bilər. O,
parolunuzu `sudo` vasitəsilə soruşur və ya `pkexec`-in soruşmasına imkan verir. Parol saxlanmır, lakin root girişi
son addımdan sonra bir neçə dəqiqə açıq qalır və Navigator-dan çıxanda bağlanır.

## Root kimi sualı

Kopyalama, köçürmə, silmə, ad dəyişmə, qovluq və ya link yaratma, atributları dəyişmə, redaktorda saxlama və ya
faylı oxuma rədd edildikdə, mesaj *Root kimi* təklif edir: davam ediləcək daha çox fayl olduqda, kopyalama və ya
silmədə olduğu kimi, *Burax* və *Ləğv et*-in yanında, əks halda yalnız *Ləğv et*-in yanında. Onu seçin, parolunuzu
verin və addım root kimi yenidən edilir -- eyni əməliyyatın sonrakı hər addımı da, yenidən soruşmadan.

Oxuya bilmədiyiniz qovluğa keçmək eyni sualı verir. Cavablandırıldıqda panel qovluğu root kimi siyahılayır: yolu
`root:///path` kimi göstərilir və kopyalama, silmə, baxış, redaktə və digərləri orada hər yerdəki kimi işləyir.
Root kimi yox, sizin adınızdan işləyəcək əmrlər, məsələn *Panelə* və *Sərt linkləri göstər*, orada solğun olur.
Oxuya bildiyiniz qovluğa yuxarı çıxmaq panelı diskə qaytarır.

## Root girişi

*Utilitlər > Root girişini yüksəlt* parolu bir dəfə soruşur və root girişini açıq saxlayır: o bağlanana qədər,
oxuya bilmədiyiniz qovluq soruşmadan root kimi açılır və [konsol](console.md) panelı izləyən root shell-i işlədir.
O açıq olarkən, menyu zolağında saatın yanında, menyu zolağı gizli olduqda və ya konsol göstərildikdə düymə
zolağında *ROOT* göstərilir.

*Utilitlər > Root girişini bağla* -- root girişi açıq olarkən adı dəyişən eyni bənd -- və ya *ROOT*-a klik onu
bağlayır: root kimi gəzən panellər diskə qayıdır və konsol sizin öz shell-inizə qayıdır.

Root girişi bir müddət istifadə edilmədikdə də öz-özünə bağlanır və Navigator-dan çıxanda həmişə bağlanır.

## Parametrlər

Parametrlərin [Sistem](settings.md#sistem) səhifəsində:

- *Root girişi* root olmağın yolunu seçir: *Avto* `sudo`, o olmasa `pkexec` işlədir; *sudo* və *pkexec* yalnız
  həmin birini işlədir; *Təklif etmə* onu söndürür. *Təklif etmə* ilə və ya heç bir proqram quraşdırılmayanda,
  heç nə *Root kimi* təklif etmir.
- *Boşda root-u açıq saxla* root girişinin son addımdan sonra neçə dəqiqə açıq qaldığıdır. `0` olduqda hər əməliyyat
  bitən kimi bağlanır.

Navigator artıq root kimi işlədikdə heç nə təklif edilmir: hər addım rootundur.
