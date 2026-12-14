<!-- source: 89d12b181222 -->
# Vidcet vitrini

navkit və navml-in paylaşdığı hər vidcet, hər biri üçün bir səhifə: necə göründüyü, `.nml`-də necə elan olunduğu,
Python-da necə qurulduğu, onun xassələri, hadisələri və düymələri. Şəkilləri hər səhifənin öz Python nümunəsindən,
Navigator-un standart temasında `tools/widget_shots.py` çəkir.

Bunların bir-birinə necə uyğunlaşdığını öyrənmək üçün əvvəlcə
[Dialoqlar və idarəetmə elementləri](../09-dialogs-and-controls.md) və
[Python-dan vidcetlər](../11-widgets-from-python.md) bələdçilərini oxuyun.

## Mətn və düymələr

- [StaticText](static-text.md) -- heç vaxt fokus almayan mətn, sətirlərə bölünən və ya bölünməyən
- [Label](label.md) -- işarələnmiş hərfi başqa idarəetmə elementinə fokus verən başlıq
- [Button](button.md) -- basılan düymə: əmr və ya emal ediləcək klik
- [ButtonRow](button-row.md) -- dialoqun öz düymələri, sırada mərkəzə düzülmüş

## Daxiletmə

- [InputLine](input-line.md) -- redaktə olunan bir sətir mətn
- [Field](field.md) -- bir sırada başlıq, daxiletmə sətri və tarixçə düyməsi
- [MaskedLine](masked-line.md) -- yalnız maskasının icazə verdiyini qəbul edən sətir
- [MaskedField](masked-field.md) -- başlığı ilə birlikdə maskalı sətir
- [HexLine](hex-line.md) -- onaltılıq yazılan baytlar

## Seçimlər

- [CheckBoxes](check-boxes.md) -- bir neçə açıq/qapalı açar, bitlərdən ibarət bir qiymət
- [RadioButtons](radio-buttons.md) -- bir neçəsindən bir seçim
- [ChoiceLine](choice-line.md) -- bir neçəsindən bir seçim, bir sətirdə göstərilir
- [ChoiceField](choice-field.md) -- başlığı ilə birlikdə seçim sətri
- [DropDown](drop-down.md) -- sətrin altına açılan siyahı
- [ColorSelector](color-selector.md) -- on altı rəngdən seçilən ön plan və fon rəngi

## Siyahılar və ağaclar

- [ListViewer](list-viewer.md) -- kursoru olan sürüşən siyahı
- [TreeView](tree-view.md) -- budaqlarını açıb-bağlayan ağac
- [HistoryList](history-list.md) -- əvvəllər yazılmış sətirlər və onların arxasındakı `History`
- [FileList](file-list.md) -- fayl dialoqu üçün qovluğun faylları
- [FileDialog](file-dialog.md) -- faylı açmaq və ya saxlamaq

## Tarixlər və vaxtlar

- [DateField](date-field.md) -- hissə-hissə yazılan tarix, təqvim düyməsi ilə
- [DateButton](date-button.md) -- təqvim açan düymə və içindəki `Calendar`
- [TimeField](time-field.md) -- hissə-hissə yazılan vaxt, seçici düyməsi ilə
- [TimeButton](time-button.md) -- vaxt seçicisi açan düymə

## Dialoqlar və qruplaşdırma

- [Modal](modal.md) -- bağlanana qədər klaviaturanı özünə götürən çərçivəli qutu
- [Dialog](dialog.md) -- düymələr sırası və cavabı olan modal
- [GroupBox](group-box.md) -- əlaqəli idarəetmə elementlərinin ətrafında başlıqlı çərçivə
- [ScrollBar](scroll-bar.md) -- oxları və sürgüsü olan zolaq
- [TabView](tab-view.md) -- tabların arxasındakı səhifələr və onlardan biri olan `TabPage`
- [TabStrip](tab-strip.md) -- təkbaşına tablar sırası

## Yerləşmələr

- [HorizontalLayout](horizontal-layout.md) -- yan-yana uşaq elementlər
- [VerticalLayout](vertical-layout.md) -- biri digərinin altında uşaq elementlər
- [GridLayout](grid-layout.md) -- sətir və sütunlarda uşaq elementlər
- [DockLayout](dock-layout.md) -- kənarlara yapışdırılmış uşaq elementlər, biri qalan yeri doldurur
- [StackLayout](stack-layout.md) -- bir-birinin üstündə uşaq elementlər, biri göstərilir
- [Spacer](spacer.md) -- yerləşmənin uzatdığı boş yer

## Pəncərələr

- [Desktop](desktop.md) -- pəncərələrin yaşadığı təbəqə
- [Window](window.md) -- yerini və ölçüsünü dəyişən, böyüyən çərçivəli pəncərə
- [WindowList](window-list.md) -- açıq pəncərələr siyahı kimi
- [WindowStrip](window-strip.md) -- açıq pəncərələr tablar sırası kimi
- [WindowManagerDialog](window-manager-dialog.md) -- pəncərələri sadalayan, aralarında keçid edən və onları bağlayan
  dialoq

## Menyular

- [MenuBar](menu-bar.md) -- menyular sırası, `SubMenu`, `MenuItem` və `MenuLine` ilə
- [MenuBox](menu-box.md) -- menyunun aşağı açdığı qutu
- [PopupMenu](popup-menu.md) -- istənilən yerdə göstərilən və seçilmiş bəndi cavab verən menyu
- [ContextMenu](context-menu.md) -- sağ klik menyusu

## Geri bildirim və vaxt

- [ProgressBar](progress-bar.md) -- işin nə qədərinin görüldüyü
- [Spinner](spinner.md) -- uzunluğu bilinməyən, davam edən iş
- [Toast](toast.md) -- öz-özünə yox olan qısa bildiriş
- [Timer](timer.md) -- nişanlamada elan edilən, müəyyən aralıqlarla gələn tıqqıltı
- [OptionStrip](option-strip.md) -- çərçivənin kənarı boyunca açarlar

## Özünüzünkünü qurmaq

- [Control](control.md) -- dialoq klaviaturasının çatdığı hər idarəetmə elementinin bazası
- [Cluster](cluster.md) -- seçim qutularının və radio düymələrinin bazası
- [Widget](widget.md) -- navkit-in ekrandakı hər şeyin bazası
- [Tooltip](tooltip.md) -- vidcetin üzərində göstərilən ipucu
