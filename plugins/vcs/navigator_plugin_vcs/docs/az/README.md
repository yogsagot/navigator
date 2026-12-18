# Versiya nəzarəti

Versiya nəzarəti plagini Mercurial, Subversion və Jujutsu iş nüsxələri üçün panellərdəki faylları işarələyir, necə ki
git plagini onları git üçün işarələyir. İş nüsxəsinin qovluğunda dəyişmiş hər element adından sonra bir hərf alır,
`Seçimlər > Rənglər` bölməsinin *VCS* elementlərinin rənglərində:

| Hərf | Mənası |
|---|---|
| `M` | Dəyişdirilib |
| `A` | Əlavə edilib |
| `D` | Silinib və ya diskdə yoxdur |
| `R` | Adı dəyişdirilib və ya əvəz edilib |
| `U` | Münaqişədədir |
| `?` | İzlənmir (Mercurial və Subversion; Jujutsu hər faylı izləyir) |
| `!` | Nəzərə alınmır, bu parametrlərdə istənildikdə |

Qovluq altında dəyişənlərin ən güclü hərfini alır, ona görə də dəyişikliyi yuxarıdan aşağı izləyə bilərsiniz.

Hərflər panel öz qovluğunu oxuyanda arxa planda `hg status`, `svn status` və ya `jj diff --summary` işə salınaraq
oxunur: panel onları gözləmir və onlar bir an sonra görünür. Panel yenidən oxunduqca onlar da yenidən oxunur (`Ctrl+R`,
kopyalamadan sonra, fayl saxlananda). İş nüsxəsinə heç nə yazılmır və heç bir serverdən heç nə soruşulmur:
Subversion-un vəziyyəti yalnız iş nüsxəsinin vəziyyətidir. Jujutsu hər `jj` əmri kimi əvvəlcə iş nüsxəsinin
dəyişikliklərini qeydə alır.

Hər növün əmri quraşdırılmış olmalıdır (`hg`, `svn`, `jj`); o olmadan həmin növün iş nüsxələri sadəcə heç bir hərf
göstərmir.

## Jujutsu və git birlikdə

`jj git init --colocate` ilə yaradılmış Jujutsu deposu həm də git deposudur və orada git plaginin hərfləri görünür.
Plagin belə deponu git-ə buraxır, əgər *colocated_jj* təyin edilməyibsə; təyin edildikdə Jujutsu-nun hərfi də, git-in
hərfinin solunda göstərilir.

## Parametrlər

`navigator.ini` faylında, `[plugin_vcs]` altında:

| Parametr | Nə edir |
|---|---|
| `mercurial`, `subversion`, `jujutsu` | Hər növ yandırılıb və ya söndürülüb (əvvəlcə hamısı yandırılıb) |
| `colocated_jj` | Həm də git deposu olan depoda Jujutsu-nun hərfləri (əvvəlcə söndürülüb) |
| `show_ignored` | Nəzərə alınmayan faylları `!` ilə işarələmək (əvvəlcə söndürülüb: böyük iş nüsxələrində daha yavaşdır) |
