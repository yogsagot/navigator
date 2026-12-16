<!-- source: 89d12b181222 -->
# विजेट प्रदर्शनी

navkit र navml ले साझा गर्ने हरेक विजेट, हरेकको एउटा पृष्ठ: यो कस्तो देखिन्छ, यसलाई `.nml` मा कसरी घोषणा गर्ने, Python मा कसरी बनाउने, र यसका प्रोपर्टी, इभेन्ट र कुञ्जीहरू। चित्रहरू हरेक पृष्ठको आफ्नै Python उदाहरणबाट, Navigator को पूर्वनिर्धारित थिममा, `tools/widget_shots.py` ले पेन्ट गर्छ।

यी कसरी एकसाथ मिल्छन् भन्ने बुझ्न पहिले [संवाद बाकस र कन्ट्रोलहरू](../09-dialogs-and-controls.md) र [Python बाट विजेटहरू](../11-widgets-from-python.md) पढ्नुहोस्।

## पाठ र बटनहरू

- [StaticText](static-text.md) -- कहिल्यै फोकस नहुने पाठ, र्‍याप गरिएको वा नगरिएको
- [Label](label.md) -- एउटा क्याप्सन, जसको चिन्ह लगाइएको अक्षरले अर्को कन्ट्रोलमा फोकस लैजान्छ
- [Button](button.md) -- थिच्ने बटन: एउटा आदेश, वा ह्यान्डल गर्नुपर्ने क्लिक
- [ButtonRow](button-row.md) -- संवाद बाकसका आफ्नै बटनहरू, एउटा पङ्क्तिमा बीचमा मिलाइएका

## इनपुट

- [InputLine](input-line.md) -- सम्पादन गर्न मिल्ने पाठको एउटा लाइन
- [Field](field.md) -- एउटा पङ्क्तिमा क्याप्सन, इनपुट लाइन र इतिहास बटन
- [MaskedLine](masked-line.md) -- आफ्नो मास्कले दिएको मात्र लिने लाइन
- [MaskedField](masked-field.md) -- क्याप्सनसहितको मास्क गरिएको लाइन
- [HexLine](hex-line.md) -- हेक्साडेसिमलमा टाइप गरिने बाइटहरू

## छनोटहरू

- [CheckBoxes](check-boxes.md) -- धेरै अन/अफ स्विचहरू, बिटहरूको एउटै मान
- [RadioButtons](radio-buttons.md) -- धेरैमध्ये एउटा छनोट
- [ChoiceLine](choice-line.md) -- धेरैमध्ये एउटा छनोट, एउटै लाइनमा देखाइने
- [ChoiceField](choice-field.md) -- क्याप्सनसहितको छनोट लाइन
- [DropDown](drop-down.md) -- एउटा लाइनमुनि ड्रप हुने सूची
- [ColorSelector](color-selector.md) -- सोह्र रङमध्येबाट छानिने अग्रभूमि र पृष्ठभूमि रङ

## सूची र रूखहरू

- [ListViewer](list-viewer.md) -- कर्सरसहितको स्क्रोल हुने सूची
- [TreeView](tree-view.md) -- आफ्ना हाँगाहरू खोल्ने र बन्द गर्ने रूख
- [HistoryList](history-list.md) -- पहिले टाइप गरिएका लाइनहरू, र तिनको पछाडिको `History`
- [FileList](file-list.md) -- फाइल संवाद बाकसका लागि, एउटा फोल्डरका फाइलहरू
- [FileDialog](file-dialog.md) -- फाइल खोल्नु वा सेभ गर्नु

## मिति र समय

- [DateField](date-field.md) -- भागभागमा टाइप गरिने मिति, पात्रो बटनसहित
- [DateButton](date-button.md) -- पात्रो ड्रप गर्ने बटन, र त्यसभित्रको `Calendar`
- [TimeField](time-field.md) -- भागभागमा टाइप गरिने समय, पिकर बटनसहित
- [TimeButton](time-button.md) -- समय पिकर ड्रप गर्ने बटन

## संवाद बाकस र समूहीकरण

- [Modal](modal.md) -- बन्द नहुन्जेल किबोर्ड लिने फ्रेमसहितको बाकस
- [Dialog](dialog.md) -- बटनहरूको पङ्क्ति र एउटा उत्तरसहितको मोडल
- [GroupBox](group-box.md) -- सम्बन्धित कन्ट्रोलहरू वरिपरि क्याप्सनसहितको फ्रेम
- [ScrollBar](scroll-bar.md) -- एरो र थम्बसहितको पट्टी
- [TabView](tab-view.md) -- ट्याबहरूपछाडिका पृष्ठहरू, र तीमध्ये एउटा हुने `TabPage`
- [TabStrip](tab-strip.md) -- आफैँमा ट्याबहरूको एउटा पङ्क्ति

## लेआउटहरू

- [HorizontalLayout](horizontal-layout.md) -- छेउछेउमा चाइल्डहरू
- [VerticalLayout](vertical-layout.md) -- एकमुनि अर्को चाइल्डहरू
- [GridLayout](grid-layout.md) -- पङ्क्ति र स्तम्भहरूमा चाइल्डहरू
- [DockLayout](dock-layout.md) -- किनारहरूमा डक गरिएका चाइल्डहरू, एउटाले बाँकी ठाउँ भर्ने
- [StackLayout](stack-layout.md) -- एकमाथि अर्को चाइल्डहरू, एउटा देखाइने
- [Spacer](spacer.md) -- लेआउटले तन्काउने खाली ठाउँ

## विन्डोहरू

- [Desktop](desktop.md) -- विन्डोहरू बस्ने तह
- [Window](window.md) -- सर्ने, आकार बदल्ने र ठूलो हुने फ्रेमसहितको विन्डो
- [WindowList](window-list.md) -- खुला विन्डोहरू सूचीको रूपमा
- [WindowStrip](window-strip.md) -- खुला विन्डोहरू ट्याबहरूको पङ्क्तिको रूपमा
- [WindowManagerDialog](window-manager-dialog.md) -- विन्डोहरूको सूची देखाउने, बदल्ने र बन्द गर्ने संवाद बाकस

## मेनुहरू

- [MenuBar](menu-bar.md) -- मेनुहरूको पङ्क्ति, `SubMenu`, `MenuItem` र `MenuLine` सहित
- [MenuBox](menu-box.md) -- मेनुले तल खोल्ने बाकस
- [PopupMenu](popup-menu.md) -- जहाँसुकै देखाइने र छानिएको वस्तु उत्तरमा दिने मेनु
- [ContextMenu](context-menu.md) -- दायाँ-क्लिकको मेनु

## प्रतिक्रिया र समय

- [ProgressBar](progress-bar.md) -- कामको कति भाग सकियो
- [Spinner](spinner.md) -- चलिरहेको काम, जसको लम्बाइ थाहा छैन
- [Toast](toast.md) -- आफैँ हराउने छोटो सन्देश
- [Timer](timer.md) -- मार्कअपमा घोषणा गरिएको, निश्चित अन्तरालमा आउने टिक
- [OptionStrip](option-strip.md) -- फ्रेमको किनारमा स्विचहरू

## आफ्नै बनाउनु

- [Control](control.md) -- संवाद बाकसको किबोर्ड पुग्ने हरेक कन्ट्रोलको बेस
- [Cluster](cluster.md) -- चेक बाकस र रेडियो बटनहरूको बेस
- [Widget](widget.md) -- स्क्रिनमा भएका सबै कुराको navkit को बेस
- [Tooltip](tooltip.md) -- विजेटमाथि देखाइने सङ्केत
