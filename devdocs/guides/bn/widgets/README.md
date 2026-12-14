<!-- source: 89d12b181222 -->
# উইজেট শোরুম

navkit ও navml যে উইজেটগুলো ভাগাভাগি করে, তার প্রতিটির জন্য একটি করে পাতা: দেখতে কেমন, `.nml`-এ কীভাবে ঘোষণা করবেন, Python-এ কীভাবে তৈরি করবেন, এবং তার প্রপার্টি, ইভেন্ট ও কী। ছবিগুলো প্রতিটি পাতার নিজস্ব Python উদাহরণ থেকে, Navigator-এর ডিফল্ট থিমে, `tools/widget_shots.py` দিয়ে আঁকা।

এগুলো কীভাবে একসাথে খাপ খায়, তা জানতে আগে [ডায়ালগ ও কন্ট্রোল](../09-dialogs-and-controls.md) ও [Python থেকে উইজেট](../11-widgets-from-python.md) পড়ুন।

## লেখা ও বোতাম

- [StaticText](static-text.md) -- যে লেখা কখনো ফোকাস পায় না, মোড়ানো বা না-মোড়ানো
- [Label](label.md) -- একটি ক্যাপশন, যার চিহ্নিত অক্ষর অন্য একটি কন্ট্রোলে ফোকাস দেয়
- [Button](button.md) -- একটি চাপ-বোতাম: একটি কমান্ড, বা সামলানোর মতো একটি ক্লিক
- [ButtonRow](button-row.md) -- ডায়ালগের নিজস্ব বোতামগুলো, এক সারিতে মাঝখানে বসানো

## ইনপুট

- [InputLine](input-line.md) -- সম্পাদনযোগ্য লেখার একটি লাইন
- [Field](field.md) -- এক সারিতে একটি ক্যাপশন, একটি ইনপুট লাইন ও একটি ইতিহাস বোতাম
- [MaskedLine](masked-line.md) -- যে লাইন কেবল তার মাস্ক যা অনুমতি দেয় তা-ই নেয়
- [MaskedField](masked-field.md) -- ক্যাপশনসহ একটি মাস্কড লাইন
- [HexLine](hex-line.md) -- হেক্সাডেসিমালে টাইপ করা বাইট

## বাছাই

- [CheckBoxes](check-boxes.md) -- কয়েকটি চালু/বন্ধ সুইচ, বিটের একটি মান
- [RadioButtons](radio-buttons.md) -- কয়েকটির মধ্যে একটি বাছাই
- [ChoiceLine](choice-line.md) -- কয়েকটির মধ্যে একটি বাছাই, এক লাইনে দেখানো
- [ChoiceField](choice-field.md) -- ক্যাপশনসহ একটি বাছাই লাইন
- [DropDown](drop-down.md) -- একটি লাইনের নিচে নামা একটি তালিকা
- [ColorSelector](color-selector.md) -- ষোলোটি রং থেকে বেছে নেওয়া একটি সামনের ও একটি পেছনের রং

## তালিকা ও ট্রি

- [ListViewer](list-viewer.md) -- কার্সরসহ একটি স্ক্রল করা তালিকা
- [TreeView](tree-view.md) -- যে ট্রি তার শাখাগুলো খোলে ও বন্ধ করে
- [HistoryList](history-list.md) -- আগে টাইপ করা লাইনগুলো, এবং তাদের পেছনের `History`
- [FileList](file-list.md) -- একটি ডিরেক্টরির ফাইলগুলো, একটি ফাইল ডায়ালগের জন্য
- [FileDialog](file-dialog.md) -- একটি ফাইল খোলা বা সংরক্ষণ করা

## তারিখ ও সময়

- [DateField](date-field.md) -- অংশে অংশে টাইপ করা একটি তারিখ, ক্যালেন্ডার বোতামসহ
- [DateButton](date-button.md) -- যে বোতাম একটি ক্যালেন্ডার নামায়, এবং তার ভেতরের `Calendar`
- [TimeField](time-field.md) -- অংশে অংশে টাইপ করা একটি সময়, পিকার বোতামসহ
- [TimeButton](time-button.md) -- যে বোতাম একটি সময় পিকার নামায়

## ডায়ালগ ও গ্রুপিং

- [Modal](modal.md) -- ফ্রেমে ঘেরা একটি বক্স, যা বন্ধ না হওয়া পর্যন্ত কীবোর্ড ধরে রাখে
- [Dialog](dialog.md) -- এক সারি বোতাম ও একটি উত্তরসহ একটি মোডাল
- [GroupBox](group-box.md) -- সম্পর্কিত কন্ট্রোলগুলোর চারপাশে ক্যাপশনসহ একটি ফ্রেম
- [ScrollBar](scroll-bar.md) -- তীর ও থাম্বসহ একটি বার
- [TabView](tab-view.md) -- ট্যাবের পেছনে পাতা, এবং যে `TabPage` তাদের একটি
- [TabStrip](tab-strip.md) -- আলাদাভাবে এক সারি ট্যাব

## লেআউট

- [HorizontalLayout](horizontal-layout.md) -- পাশাপাশি চাইল্ড
- [VerticalLayout](vertical-layout.md) -- একটির নিচে আরেকটি চাইল্ড
- [GridLayout](grid-layout.md) -- সারি ও কলামে চাইল্ড
- [DockLayout](dock-layout.md) -- প্রান্তে ডক করা চাইল্ড, একটি বাকিটা ভরায়
- [StackLayout](stack-layout.md) -- একটির ওপর আরেকটি চাইল্ড, একটি দেখানো
- [Spacer](spacer.md) -- খালি জায়গা, যা একটি লেআউট টেনে বড় করে

## উইন্ডো

- [Desktop](desktop.md) -- যে স্তরে উইন্ডোগুলো থাকে
- [Window](window.md) -- ফ্রেমে ঘেরা একটি উইন্ডো, যা সরে, আকার বদলায় ও জুম হয়
- [WindowList](window-list.md) -- খোলা উইন্ডোগুলো, একটি তালিকা হিসেবে
- [WindowStrip](window-strip.md) -- খোলা উইন্ডোগুলো, এক সারি ট্যাব হিসেবে
- [WindowManagerDialog](window-manager-dialog.md) -- যে ডায়ালগ উইন্ডোগুলোর তালিকা দেখায়, বদলায় ও বন্ধ করে

## মেনু

- [MenuBar](menu-bar.md) -- মেনুর সারি, `SubMenu`, `MenuItem` ও `MenuLine` সহ
- [MenuBox](menu-box.md) -- যে বক্স একটি মেনু নামায়
- [PopupMenu](popup-menu.md) -- যেকোনো জায়গায় দেখানো একটি মেনু, যা বেছে নেওয়া আইটেমটি উত্তর দেয়
- [ContextMenu](context-menu.md) -- ডান-ক্লিকের মেনু

## প্রতিক্রিয়া ও সময়

- [ProgressBar](progress-bar.md) -- একটি কাজের কতটা শেষ হয়েছে
- [Spinner](spinner.md) -- চলমান কাজ, যার দৈর্ঘ্য অজানা
- [Toast](toast.md) -- একটি ছোট বার্তা, যা নিজে থেকেই চলে যায়
- [Timer](timer.md) -- মার্কআপে ঘোষিত, নির্দিষ্ট সময় পরপর একটি টিক
- [OptionStrip](option-strip.md) -- একটি ফ্রেমের প্রান্ত বরাবর সুইচ

## নিজের বানানো

- [Control](control.md) -- ডায়ালগের কীবোর্ড যেখানে পৌঁছায়, এমন প্রতিটি কন্ট্রোলের বেস ক্লাস
- [Cluster](cluster.md) -- চেক বক্স ও রেডিও বোতামের বেস ক্লাস
- [Widget](widget.md) -- স্ক্রিনের সবকিছুর জন্য navkit-এর বেস ক্লাস
- [Tooltip](tooltip.md) -- একটি উইজেটের ওপর দেখানো হিন্ট
