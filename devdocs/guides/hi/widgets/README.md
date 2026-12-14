<!-- source: 89d12b181222 -->
# विजेट शोरूम

navkit और navml में साझा हर विजेट, एक-एक पृष्ठ पर: वह कैसा दिखता है, उसे `.nml` में कैसे घोषित करें, उसे Python में कैसे बनाएँ, और उसकी प्रॉपर्टी, इवेंट और कुंजियाँ। चित्र हर पृष्ठ के अपने Python उदाहरण से, Navigator की डिफ़ॉल्ट थीम में, `tools/widget_shots.py` द्वारा पेंट किए जाते हैं।

ये आपस में कैसे जुड़ते हैं, यह जानने के लिए पहले [संवाद बॉक्स और कंट्रोल](../09-dialogs-and-controls.md) और [Python से विजेट](../11-widgets-from-python.md) पढ़ें।

## पाठ और बटन

- [StaticText](static-text.md) -- ऐसा पाठ जिस पर कभी फ़ोकस नहीं आता, रैप किया हुआ या नहीं
- [Label](label.md) -- एक कैप्शन, जिसका चिह्नित अक्षर किसी दूसरे कंट्रोल पर फ़ोकस ले जाता है
- [Button](button.md) -- एक पुश बटन: एक कमांड, या सँभालने के लिए एक क्लिक
- [ButtonRow](button-row.md) -- संवाद बॉक्स के अपने बटन, एक पंक्ति में बीच में रखे गए

## इनपुट

- [InputLine](input-line.md) -- संपादन योग्य पाठ की एक पंक्ति
- [Field](field.md) -- एक पंक्ति में कैप्शन, इनपुट पंक्ति और हिस्ट्री बटन
- [MaskedLine](masked-line.md) -- ऐसी पंक्ति जो केवल वही लेती है जो उसका मास्क अनुमति देता है
- [MaskedField](masked-field.md) -- अपने कैप्शन के साथ एक मास्क वाली पंक्ति
- [HexLine](hex-line.md) -- हेक्साडेसिमल में टाइप किए गए बाइट

## विकल्प

- [CheckBoxes](check-boxes.md) -- कई चालू/बंद स्विच, बिट्स का एक मान
- [RadioButtons](radio-buttons.md) -- कई में से एक विकल्प
- [ChoiceLine](choice-line.md) -- कई में से एक विकल्प, एक पंक्ति में दिखाया गया
- [ChoiceField](choice-field.md) -- अपने कैप्शन के साथ एक विकल्प पंक्ति
- [DropDown](drop-down.md) -- एक सूची जो किसी पंक्ति के नीचे खुलती है
- [ColorSelector](color-selector.md) -- सोलह रंगों में से चुना गया अग्रभूमि और पृष्ठभूमि रंग

## सूचियाँ और ट्री

- [ListViewer](list-viewer.md) -- कर्सर वाली एक स्क्रॉल होने वाली सूची
- [TreeView](tree-view.md) -- एक ट्री जो अपनी शाखाएँ खोलता और बंद करता है
- [HistoryList](history-list.md) -- पहले टाइप की गई पंक्तियाँ, और उनके पीछे का `History`
- [FileList](file-list.md) -- किसी निर्देशिका की फ़ाइलें, फ़ाइल संवाद बॉक्स के लिए
- [FileDialog](file-dialog.md) -- फ़ाइल खोलना या सहेजना

## तारीख़ और समय

- [DateField](date-field.md) -- भागों में टाइप की गई तारीख़, कैलेंडर बटन के साथ
- [DateButton](date-button.md) -- एक बटन जो कैलेंडर खोलता है, और उसके भीतर का `Calendar`
- [TimeField](time-field.md) -- भागों में टाइप किया गया समय, पिकर बटन के साथ
- [TimeButton](time-button.md) -- एक बटन जो टाइम पिकर खोलता है

## संवाद बॉक्स और समूहन

- [Modal](modal.md) -- फ़्रेम वाला बॉक्स, जो बंद होने तक कीबोर्ड अपने पास रखता है
- [Dialog](dialog.md) -- बटनों की पंक्ति और एक उत्तर वाला मोडल
- [GroupBox](group-box.md) -- संबंधित कंट्रोलों के चारों ओर कैप्शन वाला फ़्रेम
- [ScrollBar](scroll-bar.md) -- तीरों और थंब वाली एक पट्टी
- [TabView](tab-view.md) -- टैबों के पीछे पृष्ठ, और `TabPage`, जो उनमें से एक है
- [TabStrip](tab-strip.md) -- अपने आप में टैबों की एक पंक्ति

## लेआउट

- [HorizontalLayout](horizontal-layout.md) -- चाइल्ड अगल-बगल
- [VerticalLayout](vertical-layout.md) -- चाइल्ड एक के नीचे एक
- [GridLayout](grid-layout.md) -- चाइल्ड पंक्तियों और कॉलमों में
- [DockLayout](dock-layout.md) -- किनारों से सटे चाइल्ड, एक बाकी जगह भरता है
- [StackLayout](stack-layout.md) -- एक-दूसरे के ऊपर रखे चाइल्ड, एक दिखाया गया
- [Spacer](spacer.md) -- खाली जगह, जिसे लेआउट फैलाता है

## विंडो

- [Desktop](desktop.md) -- वह परत जिस पर विंडो रहती हैं
- [Window](window.md) -- फ़्रेम वाली विंडो, जो खिसकती है, आकार बदलती है और ज़ूम होती है
- [WindowList](window-list.md) -- खुली विंडो एक सूची के रूप में
- [WindowStrip](window-strip.md) -- खुली विंडो टैबों की एक पंक्ति के रूप में
- [WindowManagerDialog](window-manager-dialog.md) -- वह संवाद बॉक्स जो विंडो सूचीबद्ध करता है, उनमें स्विच करता है और उन्हें बंद करता है

## मेनू

- [MenuBar](menu-bar.md) -- मेनुओं की पंक्ति, `SubMenu`, `MenuItem` और `MenuLine` के साथ
- [MenuBox](menu-box.md) -- वह बॉक्स जो मेनू नीचे खोलता है
- [PopupMenu](popup-menu.md) -- कहीं भी दिखाया जाने वाला मेनू, जो चुने गए आइटम को उत्तर के रूप में देता है
- [ContextMenu](context-menu.md) -- दाएँ क्लिक का मेनू

## प्रतिक्रिया और समय

- [ProgressBar](progress-bar.md) -- किसी काम का कितना भाग पूरा हुआ
- [Spinner](spinner.md) -- अज्ञात अवधि का चल रहा काम
- [Toast](toast.md) -- एक छोटा संदेश जो अपने आप चला जाता है
- [Timer](timer.md) -- हर कुछ समय पर एक टिक, मार्कअप में घोषित
- [OptionStrip](option-strip.md) -- फ़्रेम के किनारे पर स्विच

## अपना विजेट बनाना

- [Control](control.md) -- हर उस कंट्रोल का बेस, जिस तक संवाद बॉक्स का कीबोर्ड पहुँचता है
- [Cluster](cluster.md) -- चेक बॉक्स और रेडियो बटन का बेस
- [Widget](widget.md) -- स्क्रीन पर हर चीज़ का navkit बेस
- [Tooltip](tooltip.md) -- किसी विजेट के ऊपर दिखने वाला हिंट
