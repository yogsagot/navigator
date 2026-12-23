#!/usr/bin/env python3
"""Build Navigator's website: Help's Markdown pages under ``docs/`` as a plain
static HTML site that looks like Navigator itself (the ``navigator-website``
skill).

    ./venv/bin/python tools/website/build.py [--out build/site]
        [--base-url https://navigatorfm.org/] [--language CODE]... [--check]

Every link the site writes is relative, so one build serves at a domain's root
(navigatorfm.org) and under a path (yogsagot.github.io/navigator/) alike;
``--base-url`` only names the canonical address, for ``<link rel=canonical>``,
the language alternates and ``sitemap.xml``.

The developer documentation under ``devdocs/`` is built beside it under
``dev/``: the programming guides in every language built (a page not yet
translated in English, with a note), the library reference ``tools/apidoc.py``
generates in English only (the ``developer-docs`` skill).

``CODE/themes/`` is, in each language, a gallery of the shipped themes and a
page for each, every screen painted at every build by ``tools/screenshot.py``
in that theme and language (``theme_pages.py``, slow: hundreds of paints a
language); ``--theme NAME`` builds only those named, ``--no-themes`` none.

The colours are read from ``navigator/styles/themes/default.nss`` at every
build (``assets/palette.css``), so the site follows the palette; the Markdown
is the subset Help renders, with heading anchors made by Help's own ``slug``.

``--check`` builds into a temporary directory and exits 1 when a link or an
anchor leads nowhere, a picture has no alt text, or a heading's anchor differs
from the one Help gives it.
"""

from __future__ import annotations

import argparse
import html
import os
import re
import shutil
import string
import sys
import tempfile
from dataclasses import dataclass, field
from html.parser import HTMLParser
from pathlib import Path, PurePosixPath
from urllib.parse import quote, unquote

ROOT = Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from markdown_it import MarkdownIt  # noqa: E402
from markdown_it.token import Token  # noqa: E402
from pygments import highlight  # noqa: E402
from pygments.formatters import HtmlFormatter  # noqa: E402
from pygments.lexers import get_lexer_by_name  # noqa: E402
from pygments.util import ClassNotFound  # noqa: E402

from navkit import style as _style  # noqa: E402
from navkit.capabilities import VGA_PALETTE  # noqa: E402
from navkit.stylesheet import variables_in  # noqa: E402
from navigator.lib.viewer import markdown as help_markdown  # noqa: E402
from navigator.lib.highlight.lexers import NmlLexer, NssLexer  # noqa: E402
from navigator.lib.viewer.layout import slug  # noqa: E402

sys.path.insert(0, str(ROOT / "tools"))
import guides as dev_guides  # noqa: E402
import apidoc  # noqa: E402
sys.path.insert(0, str(Path(__file__).resolve().parent))
import theme_pages  # noqa: E402
from navigator.lib.help.pages import aliases as help_pages_aliases  # noqa: E402

HERE = Path(__file__).resolve().parent
DOCS = ROOT / "docs"
#: Navigator's own plugins, each with its manual in ``navigator_plugin_ID/docs/CODE/`` as Help's pages are.
PLUGINS = ROOT / "plugins"
DEVDOCS = ROOT / "devdocs"
#: Where the developer documentation is written in the site.
DEV = PurePosixPath("dev")
#: The reference's packages in the order the library is layered -- navkit, navml, navigator, then tools --
#: as ``tools/apidoc.py`` lists them, rather than by name.
REFERENCE_ORDER = tuple(package for _, package, _ in apidoc.SOURCES)
PALETTE = ROOT / "navigator" / "styles" / "themes" / "default.nss"
DEFAULT_OUT = ROOT / "build" / "site"
#: The themes' pictures between builds: painting them all takes long (theme_pages.paint_all).
DEFAULT_SHOT_CACHE = Path(os.environ.get("XDG_CACHE_HOME") or Path.home() / ".cache") / "navigator-site" / "theme-shots"
GITHUB = "https://github.com/yogsagot/navigator"

#: The file a built site carries so that a later build may empty the directory:
#: a directory without it is somebody's, and is refused.
MARKER = ".navigator-site"

#: What the release workflow keeps beside the site on gh-pages: the apt and dnf
#: repositories and their keys.  The site may never write these names.
#: The two fonts a visitor chooses between in the Font menu: the system's
#: monospace, or the IBM VGA's own 8x16 (static/fonts/, CC BY-SA 4.0, which
#: every page credits).  --font says which a first visit shows.
FONTS = ("system", "vga")
VGA_FONT = "WebPlus_IBM_VGA_8x16.woff"

RESERVED = {"deb", "rpm", "navigator-fm-archive-keyring.asc", "navigator-fm-archive-keyring.gpg", ".nojekyll"}


@dataclass(frozen=True)
class Language:
    """One language the site is built in: its code, its own name, its direction, and the captions
    the site's frame shows in it."""

    code: str
    name: str  # in itself
    rtl: bool
    contents: str
    install: str
    language: str
    help: str
    previous: str
    next: str
    untranslated: str
    font: str = "Font"
    font_system: str = "System monospace"
    font_vga: str = "VGA 8x16"
    # The developer documentation: its guides are translated, its reference is English only.
    guides: str = "Guides"
    reference: str = "Reference"
    developers: str = "Developers"
    programming_guides: str = "Programming guides"
    library_reference: str = "Library reference"
    outdated: str = "The English page has changed since this page was translated; it may be out of date."
    source: str = "Source code"  # the key bar's F8: the page's Markdown on GitHub (the catalogues' "Source code")
    themes: str = "Themes"  # the menu bar's: the theme gallery (theme_pages.py)

    @property
    def tag(self) -> str:
        """The BCP 47 tag HTML's ``lang`` and ``hreflang`` take: ``zh-TW`` for
        the catalogue's and directory's ``zh_TW``."""
        return self.code.replace("_", "-")

    @property
    def directory(self) -> str:
        """The directory the language's pages are written under: ``zh-tw`` for
        ``zh_TW``, kebab-case as every URL is (:func:`theme_pages.site_directory`)."""
        return theme_pages.site_directory(self.code)


LANGUAGES = [
    Language("en", "English", False, "Contents", "Install", "Language", "Help", "Previous", "Next",
             "This page has not been translated yet; it is shown in English.",
             "Font", "System monospace", "VGA 8x16"),
    Language("lv", "Latviešu", False, "Saturs", "Instalēšana", "Valoda", "Palīdzība", "Iepriekšējā", "Nākamā",
             "Šī lapa vēl nav iztulkota; tā ir parādīta angliski.",
             "Fonts", "Sistēmas vienplatuma", "VGA 8x16",
             guides="Ceļveži", reference="Rokasgrāmata", developers="Izstrādātājiem",
             programming_guides="Programmēšanas ceļveži", library_reference="Bibliotēkas rokasgrāmata",
             outdated="Angļu lapa ir mainījusies kopš šīs lapas tulkošanas; tā var būt novecojusi.", source="Pirmkods", themes="Tēmas"),
    Language("ru", "Русский", False, "Содержание", "Установка", "Язык", "Справка", "Назад", "Далее",
             "Эта страница ещё не переведена; она показана на английском.",
             "Шрифт", "Системный моноширинный", "VGA 8x16",
             guides="Руководства", reference="Справочник", developers="Разработчикам",
             programming_guides="Руководства по программированию", library_reference="Справочник по библиотеке",
             outdated="Английская страница изменилась после перевода этой страницы; перевод может быть устаревшим.", source="Исходный код", themes="Темы"),
    Language("he", "עברית", True, "תוכן", "התקנה", "שפה", "עזרה", "הקודם", "הבא",
             "דף זה עדיין לא תורגם; הוא מוצג באנגלית.",
             "גופן", "גופן המערכת ברוחב קבוע", "VGA 8x16",
             guides="מדריכים", reference="תיעוד", developers="למפתחים", programming_guides="מדריכי תכנות", library_reference="תיעוד הספרייה", outdated="הדף באנגלית השתנה מאז שדף זה תורגם; ייתכן שהוא אינו מעודכן.", source="קוד מקור", themes="ערכות"),
    Language("ar", "العربية", True, "المحتويات", "التثبيت", "اللغة", "مساعدة", "السابق", "التالي",
             "لم تُترجم هذه الصفحة بعد؛ وهي معروضة بالإنجليزية.",
             "الخط", "خط النظام الثابت العرض", "VGA 8x16",
             guides="الأدلة", reference="المرجع", developers="للمطورين", programming_guides="أدلة البرمجة", library_reference="مرجع المكتبة", outdated="تغيّرت الصفحة الإنجليزية بعد ترجمة هذه الصفحة؛ قد تكون الترجمة قديمة.", source="الشيفرة المصدرية", themes="السمات"),
    Language("ja", "日本語", False, "目次", "インストール", "言語", "ヘルプ", "前へ", "次へ",
             "このページはまだ翻訳されていないため、英語で表示しています。",
             "フォント", "システムの等幅フォント", "VGA 8x16",
             guides="ガイド", reference="リファレンス", developers="開発者向け", programming_guides="プログラミングガイド", library_reference="ライブラリリファレンス", outdated="このページの翻訳後に英語版のページが変更されました。内容が古くなっている可能性があります。", source="ソースコード", themes="テーマ"),
    Language("zh", "中文", False, "目录", "安装", "语言", "帮助", "上一页", "下一页",
             "此页面尚未翻译，以英文显示。",
             "字体", "系统等宽字体", "VGA 8x16",
             guides="指南", reference="参考", developers="开发者", programming_guides="编程指南", library_reference="库参考", outdated="本页翻译之后英文页面已有更改，内容可能已过时。", source="源代码", themes="主题"),
    Language("de", "Deutsch", False, "Inhalt", "Installation", "Sprache", "Hilfe", "Zurück", "Weiter",
             "Diese Seite ist noch nicht übersetzt; sie wird auf Englisch angezeigt.",
             "Schrift", "System-Festbreitenschrift", "VGA 8x16",
             guides="Anleitungen", reference="Referenz", developers="Für Entwickler", programming_guides="Programmieranleitungen", library_reference="Bibliotheksreferenz", outdated="Die englische Seite wurde geändert, seit diese Seite übersetzt wurde; sie ist möglicherweise veraltet.", source="Quellcode", themes="Themen"),
    Language("fr", "Français", False, "Sommaire", "Installation", "Langue", "Aide", "Précédent", "Suivant",
             "Cette page n'est pas encore traduite ; elle est affichée en anglais.",
             "Police", "Police à chasse fixe du système", "VGA 8x16",
             guides="Guides", reference="Référence", developers="Développeurs", programming_guides="Guides de programmation", library_reference="Référence de la bibliothèque", outdated="La page anglaise a changé depuis la traduction de cette page ; celle-ci est peut-être obsolète.", source="Code source", themes="Thèmes"),
    Language("es", "Español", False, "Contenido", "Instalación", "Idioma", "Ayuda", "Anterior", "Siguiente",
             "Esta página aún no está traducida; se muestra en inglés.",
             "Fuente", "Monoespaciada del sistema", "VGA 8x16",
             guides="Guías", reference="Referencia", developers="Desarrolladores", programming_guides="Guías de programación", library_reference="Referencia de la biblioteca", outdated="La página en inglés ha cambiado desde que se tradujo esta página; puede estar desactualizada.", source="Código fuente", themes="Temas"),
    Language("pt", "Português", False, "Conteúdo", "Instalação", "Idioma", "Ajuda", "Anterior", "Próxima",
             "Esta página ainda não foi traduzida; ela é exibida em inglês.",
             "Fonte", "Monoespaçada do sistema", "VGA 8x16",
             guides="Guias", reference="Referência", developers="Desenvolvedores", programming_guides="Guias de programação", library_reference="Referência da biblioteca", outdated="A página em inglês mudou desde que esta página foi traduzida; ela pode estar desatualizada.", source="Código-fonte", themes="Temas"),
    Language("it", "Italiano", False, "Sommario", "Installazione", "Lingua", "Guida", "Precedente", "Successiva",
             "Questa pagina non è ancora stata tradotta; è mostrata in inglese.",
             "Carattere", "Monospaziato di sistema", "VGA 8x16",
             guides="Guide", reference="Riferimento", developers="Sviluppatori", programming_guides="Guide alla programmazione", library_reference="Riferimento della libreria", outdated="La pagina inglese è cambiata da quando questa pagina è stata tradotta; potrebbe non essere aggiornata.", source="Codice sorgente", themes="Temi"),
    Language("ko", "한국어", False, "목차", "설치", "언어", "도움말", "이전", "다음",
             "이 페이지는 아직 번역되지 않아 영어로 표시됩니다.",
             "글꼴", "시스템 고정폭 글꼴", "VGA 8x16",
             guides="가이드", reference="레퍼런스", developers="개발자용", programming_guides="프로그래밍 가이드", library_reference="라이브러리 레퍼런스", outdated="이 페이지를 번역한 뒤 영어 페이지가 바뀌었습니다. 내용이 오래되었을 수 있습니다.", source="소스 코드", themes="테마"),
    Language("zh_TW", "繁體中文", False, "目錄", "安裝", "語言", "說明", "上一頁", "下一頁",
             "此頁面尚未翻譯，以英文顯示。",
             "字型", "系統等寬字型", "VGA 8x16",
             guides="指南", reference="參考", developers="開發人員", programming_guides="程式設計指南", library_reference="程式庫參考", outdated="本頁翻譯之後，英文頁面已有變更，內容可能已過時。", source="原始碼", themes="主題"),
    Language("uk", "Українська", False, "Зміст", "Встановлення", "Мова", "Довідка", "Назад", "Далі",
             "Цю сторінку ще не перекладено; її показано англійською.",
             "Шрифт", "Системний моноширинний", "VGA 8x16",
             guides="Посібники", reference="Довідник", developers="Розробникам", programming_guides="Посібники з програмування", library_reference="Довідник бібліотеки", outdated="Англійську сторінку змінено після перекладу цієї сторінки; переклад може бути застарілим.", source="Вихідний код", themes="Теми"),
    Language("pl", "Polski", False, "Spis treści", "Instalacja", "Język", "Pomoc", "Poprzednia", "Następna",
             "Ta strona nie została jeszcze przetłumaczona; jest wyświetlana po angielsku.",
             "Czcionka", "Systemowa o stałej szerokości", "VGA 8x16",
             guides="Przewodniki", reference="Dokumentacja", developers="Dla programistów", programming_guides="Przewodniki programisty", library_reference="Dokumentacja biblioteki", outdated="Strona angielska zmieniła się od czasu przetłumaczenia tej strony; tłumaczenie może być nieaktualne.", source="Kod źródłowy", themes="Motywy"),
    Language("tr", "Türkçe", False, "İçindekiler", "Kurulum", "Dil", "Yardım", "Önceki", "Sonraki",
             "Bu sayfa henüz çevrilmedi; İngilizce gösteriliyor.",
             "Yazı tipi", "Sistemin eş aralıklı yazı tipi", "VGA 8x16",
             guides="Kılavuzlar", reference="Başvuru", developers="Geliştiriciler için", programming_guides="Programlama kılavuzları", library_reference="Kütüphane başvurusu", outdated="Bu sayfa çevrildikten sonra İngilizce sayfa değişti; çeviri güncel olmayabilir.", source="Kaynak kod", themes="Temalar"),
    Language("nl", "Nederlands", False, "Inhoud", "Installatie", "Taal", "Help", "Vorige", "Volgende",
             "Deze pagina is nog niet vertaald; ze wordt in het Engels getoond.",
             "Lettertype", "Vaste-breedtelettertype van het systeem", "VGA 8x16",
             guides="Handleidingen", reference="Referentie", developers="Voor ontwikkelaars", programming_guides="Programmeerhandleidingen", library_reference="Bibliotheekreferentie", outdated="De Engelse pagina is gewijzigd sinds deze pagina werd vertaald; deze kan verouderd zijn.", source="Broncode", themes="Thema's"),
    Language("id", "Bahasa Indonesia", False, "Daftar isi", "Instalasi", "Bahasa", "Bantuan", "Sebelumnya", "Berikutnya",
             "Halaman ini belum diterjemahkan; ditampilkan dalam bahasa Inggris.",
             "Fon", "Fon monospasi sistem", "VGA 8x16",
             guides="Panduan", reference="Referensi", developers="Untuk Pengembang", programming_guides="Panduan pemrograman", library_reference="Referensi pustaka", outdated="Halaman bahasa Inggris telah berubah sejak halaman ini diterjemahkan; isinya mungkin sudah usang.", source="Kode sumber", themes="Tema"),
    Language("vi", "Tiếng Việt", False, "Mục lục", "Cài đặt", "Ngôn ngữ", "Trợ giúp", "Trước", "Tiếp",
             "Trang này chưa được dịch; nội dung được hiển thị bằng tiếng Anh.",
             "Phông chữ", "Phông chữ đơn cách của hệ thống", "VGA 8x16",
             guides="Hướng dẫn", reference="Tham khảo", developers="Dành cho nhà phát triển", programming_guides="Hướng dẫn lập trình", library_reference="Tài liệu tham khảo thư viện", outdated="Trang tiếng Anh đã thay đổi kể từ khi trang này được dịch; nội dung có thể đã lỗi thời.", source="Mã nguồn", themes="Chủ đề"),
    Language("th", "ไทย", False, "สารบัญ", "การติดตั้ง", "ภาษา", "วิธีใช้", "ก่อนหน้า", "ถัดไป",
             "หน้านี้ยังไม่ได้แปล จึงแสดงเป็นภาษาอังกฤษ",
             "แบบอักษร", "แบบอักษรความกว้างคงที่ของระบบ", "VGA 8x16",
             guides="คู่มือ", reference="อ้างอิง", developers="สำหรับนักพัฒนา", programming_guides="คู่มือการเขียนโปรแกรม", library_reference="เอกสารอ้างอิงไลบรารี", outdated="หน้าภาษาอังกฤษมีการเปลี่ยนแปลงหลังจากแปลหน้านี้ เนื้อหาอาจล้าสมัย", source="ซอร์สโค้ด", themes="ธีม"),
    Language("hi", "हिन्दी", False, "विषय-सूची", "इंस्टॉल", "भाषा", "सहायता", "पिछला", "अगला",
             "इस पृष्ठ का अभी अनुवाद नहीं हुआ है; यह अंग्रेज़ी में दिखाया गया है।",
             "फ़ॉन्ट", "सिस्टम का मोनोस्पेस फ़ॉन्ट", "VGA 8x16",
             guides="गाइड", reference="संदर्भ", developers="डेवलपरों के लिए", programming_guides="प्रोग्रामिंग गाइड", library_reference="लाइब्रेरी संदर्भ", outdated="इस पृष्ठ के अनुवाद के बाद अंग्रेज़ी पृष्ठ बदल गया है; यह पुराना हो सकता है।", source="स्रोत कोड", themes="थीम"),
    Language("bn", "বাংলা", False, "সূচিপত্র", "ইনস্টল", "ভাষা", "সাহায্য", "আগের", "পরের",
             "এই পাতাটি এখনও অনূদিত হয়নি; এটি ইংরেজিতে দেখানো হচ্ছে।",
             "ফন্ট", "সিস্টেমের মনোস্পেস ফন্ট", "VGA 8x16",
             guides="গাইড", reference="রেফারেন্স", developers="ডেভেলপারদের জন্য", programming_guides="প্রোগ্রামিং গাইড", library_reference="লাইব্রেরি রেফারেন্স", outdated="এই পাতা অনুবাদের পর ইংরেজি পাতাটি বদলেছে; এই অনুবাদ পুরোনো হতে পারে।", source="সোর্স কোড", themes="থিম"),
    Language("fa", "فارسی", True, "فهرست", "نصب", "زبان", "راهنما", "قبلی", "بعدی",
             "این صفحه هنوز ترجمه نشده است؛ به انگلیسی نمایش داده می‌شود.",
             "قلم", "قلم هم‌عرض سیستم", "VGA 8x16",
             guides="راهنماها", reference="مرجع", developers="برای توسعه‌دهندگان", programming_guides="راهنماهای برنامه‌نویسی", library_reference="مرجع کتابخانه", outdated="صفحهٔ انگلیسی پس از ترجمهٔ این صفحه تغییر کرده است؛ ممکن است این ترجمه قدیمی باشد.", source="کد منبع", themes="پوسته‌ها"),
    Language("ur", "اردو", True, "فہرست", "تنصیب", "زبان", "مدد", "پچھلا", "اگلا",
             "اس صفحے کا ابھی ترجمہ نہیں ہوا؛ یہ انگریزی میں دکھایا گیا ہے۔",
             "فونٹ", "سسٹم کا یکساں چوڑائی والا فونٹ", "VGA 8x16",
             guides="گائیڈز", reference="حوالہ", developers="ڈویلپرز کے لیے", programming_guides="پروگرامنگ گائیڈز", library_reference="لائبریری حوالہ", outdated="اس صفحے کے ترجمے کے بعد انگریزی صفحہ بدل گیا ہے؛ ہو سکتا ہے یہ ترجمہ پرانا ہو۔", source="سورس کوڈ", themes="تھیمز"),
    Language("cs", "Čeština", False, "Obsah", "Instalace", "Jazyk", "Nápověda", "Předchozí", "Další",
             "Tato stránka zatím není přeložena; zobrazuje se anglicky.",
             "Písmo", "Systémové neproporcionální písmo", "VGA 8x16",
             guides="Příručky", reference="Reference", developers="Pro vývojáře", programming_guides="Programátorské příručky", library_reference="Referenční příručka knihovny", outdated="Anglická stránka se od překladu této stránky změnila; překlad může být zastaralý.", source="Zdrojový kód", themes="Motivy"),
    Language("sv", "Svenska", False, "Innehåll", "Installation", "Språk", "Hjälp", "Föregående", "Nästa",
             "Den här sidan är ännu inte översatt; den visas på engelska.",
             "Typsnitt", "Systemets typsnitt med fast bredd", "VGA 8x16",
             guides="Guider", reference="Referens", developers="För utvecklare", programming_guides="Programmeringsguider", library_reference="Biblioteksreferens", outdated="Den engelska sidan har ändrats sedan den här sidan översattes; översättningen kan vara inaktuell.", source="Källkod", themes="Teman"),
    Language("ro", "Română", False, "Cuprins", "Instalare", "Limbă", "Ajutor", "Anterioara", "Următoarea",
             "Această pagină nu a fost încă tradusă; este afișată în engleză.",
             "Font", "Fontul monospațiat al sistemului", "VGA 8x16",
             guides="Ghiduri", reference="Referință", developers="Dezvoltatori", programming_guides="Ghiduri de programare", library_reference="Referința bibliotecii", outdated="Pagina în engleză s-a schimbat de când a fost tradusă această pagină; este posibil ca traducerea să fie învechită.", source="Cod sursă", themes="Teme"),
    Language("hu", "Magyar", False, "Tartalom", "Telepítés", "Nyelv", "Súgó", "Előző", "Következő",
             "Ez az oldal még nincs lefordítva, ezért angolul jelenik meg.",
             "Betűtípus", "A rendszer rögzített szélességű betűtípusa", "VGA 8x16",
             guides="Útmutatók", reference="Referencia", developers="Fejlesztőknek", programming_guides="Programozási útmutatók", library_reference="Könyvtári referencia", outdated="Az angol oldal megváltozott, amióta ezt az oldalt lefordították; lehet, hogy elavult.", source="Forráskód", themes="Témák"),
    Language("el", "Ελληνικά", False, "Περιεχόμενα", "Εγκατάσταση", "Γλώσσα", "Βοήθεια", "Προηγούμενη", "Επόμενη",
             "Αυτή η σελίδα δεν έχει μεταφραστεί ακόμη· εμφανίζεται στα αγγλικά.",
             "Γραμματοσειρά", "Η γραμματοσειρά σταθερού πλάτους του συστήματος", "VGA 8x16",
             guides="Οδηγοί", reference="Αναφορά", developers="Για προγραμματιστές", programming_guides="Οδηγοί προγραμματισμού", library_reference="Αναφορά βιβλιοθήκης", outdated="Η αγγλική σελίδα έχει αλλάξει από τότε που μεταφράστηκε αυτή η σελίδα· η μετάφραση μπορεί να είναι παρωχημένη.", source="Πηγαίος κώδικας", themes="Θέματα"),
    Language("da", "Dansk", False, "Indhold", "Installation", "Sprog", "Hjælp", "Forrige", "Næste",
             "Denne side er endnu ikke oversat; den vises på engelsk.",
             "Skrifttype", "Systemets skrifttype med fast bredde", "VGA 8x16",
             guides="Guider", reference="Reference", developers="For udviklere", programming_guides="Programmeringsguider", library_reference="Biblioteksreference", outdated="Den engelske side er ændret, siden denne side blev oversat; oversættelsen kan være forældet.", source="Kildekode", themes="Temaer"),
    Language("fi", "Suomi", False, "Sisältö", "Asennus", "Kieli", "Ohje", "Edellinen", "Seuraava",
             "Tätä sivua ei ole vielä käännetty; se näytetään englanniksi.",
             "Kirjasin", "Järjestelmän tasalevyinen kirjasin", "VGA 8x16",
             guides="Oppaat", reference="Viite", developers="Kehittäjille", programming_guides="Ohjelmointioppaat", library_reference="Kirjastoviite", outdated="Englanninkielinen sivu on muuttunut tämän sivun kääntämisen jälkeen; käännös voi olla vanhentunut.", source="Lähdekoodi", themes="Teemat"),
    Language("nb", "Norsk bokmål", False, "Innhold", "Installasjon", "Språk", "Hjelp", "Forrige", "Neste",
             "Denne siden er ikke oversatt ennå; den vises på engelsk.",
             "Skrifttype", "Systemets skrifttype med fast bredde", "VGA 8x16",
             guides="Veiledninger", reference="Referanse", developers="For utviklere", programming_guides="Programmeringsveiledninger", library_reference="Bibliotekreferanse", outdated="Den engelske siden er endret siden denne siden ble oversatt; oversettelsen kan være utdatert.", source="Kildekode", themes="Temaer"),
    Language("sk", "Slovenčina", False, "Obsah", "Inštalácia", "Jazyk", "Pomoc", "Predchádzajúca", "Nasledujúca",
             "Táto stránka ešte nie je preložená; zobrazuje sa v angličtine.",
             "Písmo", "Systémové písmo s pevnou šírkou", "VGA 8x16",
             guides="Príručky", reference="Referencia", developers="Pre vývojárov", programming_guides="Programátorské príručky", library_reference="Referenčná príručka knižnice", outdated="Anglická stránka sa od prekladu tejto stránky zmenila; preklad môže byť zastaraný.", source="Zdrojový kód", themes="Témy"),
    Language("bg", "Български", False, "Съдържание", "Инсталиране", "Език", "Помощ", "Предишна", "Следваща",
             "Тази страница още не е преведена; показва се на английски.",
             "Шрифт", "Системният моноширинен шрифт", "VGA 8x16",
             guides="Ръководства", reference="Справочник", developers="За разработчици", programming_guides="Ръководства по програмиране", library_reference="Справочник на библиотеката", outdated="Английската страница е променена, след като тази страница е преведена; възможно е преводът да е остарял.", source="Изходен код", themes="Теми"),
    Language("hr", "Hrvatski", False, "Sadržaj", "Instalacija", "Jezik", "Pomoć", "Prethodna", "Sljedeća",
             "Ova stranica još nije prevedena; prikazuje se na engleskom.",
             "Font", "Sistemski font stalne širine", "VGA 8x16",
             guides="Vodiči", reference="Referenca", developers="Za programere", programming_guides="Programerski vodiči", library_reference="Referentni priručnik knjižnice", outdated="Engleska stranica promijenila se nakon prijevoda ove stranice; prijevod je možda zastario.", source="Izvorni kod", themes="Teme"),
    Language("sr", "Српски", False, "Садржај", "Инсталација", "Језик", "Помоћ", "Претходна", "Следећа",
             "Ова страница још није преведена; приказује се на енглеском.",
             "Фонт", "Системски фонт сталне ширине", "VGA 8x16",
             guides="Водичи", reference="Референца", developers="За програмере", programming_guides="Програмерски водичи", library_reference="Референтни приручник библиотеке", outdated="Енглеска страница се променила после превода ове странице; превод је можда застарео.", source="Изворни код", themes="Теме"),
    Language("sl", "Slovenščina", False, "Kazalo", "Namestitev", "Jezik", "Pomoč", "Prejšnja", "Naslednja",
             "Ta stran še ni prevedena; prikazana je v angleščini.",
             "Pisava", "Sistemska pisava s stalno širino", "VGA 8x16",
             guides="Vodniki", reference="Referenca", developers="Za razvijalce", programming_guides="Programerski vodniki", library_reference="Referenčni priročnik knjižnice", outdated="Angleška stran se je spremenila, odkar je bila ta stran prevedena; prevod je morda zastarel.", source="Izvorna koda", themes="Teme"),
    Language("lt", "Lietuvių", False, "Turinys", "Įdiegimas", "Kalba", "Pagalba", "Ankstesnis", "Kitas",
             "Šis puslapis dar neišverstas; rodomas anglų kalba.",
             "Šriftas", "Sistemos lygiaplotis šriftas", "VGA 8x16",
             guides="Vadovai", reference="Žinynas", developers="Kūrėjams", programming_guides="Programavimo vadovai", library_reference="Bibliotekos žinynas", outdated="Angliškas puslapis pasikeitė po to, kai šis puslapis buvo išverstas; vertimas gali būti pasenęs.", source="Išeities kodas", themes="Temos"),
    Language("et", "Eesti", False, "Sisukord", "Paigaldus", "Keel", "Abi", "Eelmine", "Järgmine",
             "See leht pole veel tõlgitud; see kuvatakse inglise keeles.",
             "Font", "Süsteemi püsilaiusega font", "VGA 8x16",
             guides="Juhendid", reference="Teatmik", developers="Arendajatele", programming_guides="Programmeerimisjuhendid", library_reference="Teegi teatmik", outdated="Ingliskeelne leht on pärast selle lehe tõlkimist muutunud; tõlge võib olla aegunud.", source="Lähtekood", themes="Teemad"),
    Language("ca", "Català", False, "Contingut", "Instal·lació", "Llengua", "Ajuda", "Anterior", "Següent",
             "Aquesta pàgina encara no està traduïda; es mostra en anglès.",
             "Tipus de lletra", "El tipus de lletra monoespai del sistema", "VGA 8x16",
             guides="Guies", reference="Referència", developers="Desenvolupadors", programming_guides="Guies de programació", library_reference="Referència de la biblioteca", outdated="La pàgina en anglès ha canviat des que es va traduir aquesta pàgina; pot estar desactualitzada.", source="Codi font", themes="Temes"),
    Language("ms", "Bahasa Melayu", False, "Kandungan", "Pemasangan", "Bahasa", "Bantuan", "Sebelumnya", "Seterusnya",
             "Halaman ini belum diterjemahkan; ia dipaparkan dalam bahasa Inggeris.",
             "Fon", "Fon monoruang sistem", "VGA 8x16",
             guides="Panduan", reference="Rujukan", developers="Untuk Pembangun", programming_guides="Panduan pengaturcaraan", library_reference="Rujukan pustaka", outdated="Halaman bahasa Inggeris telah berubah sejak halaman ini diterjemahkan; ia mungkin sudah lapuk.", source="Kod sumber", themes="Tema"),
    Language("fil", "Filipino", False, "Nilalaman", "Pag-install", "Wika", "Tulong", "Nakaraan", "Susunod",
             "Hindi pa naisasalin ang pahinang ito; ipinapakita ito sa Ingles.",
             "Font", "Ang monospaced na font ng system", "VGA 8x16",
             guides="Mga gabay", reference="Sanggunian", developers="Para sa mga developer", programming_guides="Mga gabay sa programming", library_reference="Sanggunian ng library", outdated="Nagbago ang pahinang Ingles mula nang isalin ang pahinang ito; maaaring luma na ito.", source="Source code", themes="Mga tema"),
    Language("sw", "Kiswahili", False, "Yaliyomo", "Usakinishaji", "Lugha", "Usaidizi", "Iliyotangulia", "Inayofuata",
             "Ukurasa huu bado haujatafsiriwa; unaonyeshwa kwa Kiingereza.",
             "Fonti", "Fonti ya mfumo yenye upana usiobadilika", "VGA 8x16",
             guides="Miongozo", reference="Marejeo", developers="Kwa wasanidi", programming_guides="Miongozo ya upangaji programu", library_reference="Marejeo ya maktaba", outdated="Ukurasa wa Kiingereza umebadilika tangu ukurasa huu ulipotafsiriwa; huenda umepitwa na wakati.", source="Msimbo chanzo", themes="Mandhari"),
    Language("az", "Azərbaycanca", False, "Mündəricat", "Quraşdırma", "Dil", "Kömək", "Əvvəlki", "Növbəti",
             "Bu səhifə hələ tərcümə olunmayıb; ingiliscə göstərilir.",
             "Şrift", "Sistemin eyni enli şrifti", "VGA 8x16",
             guides="Bələdçilər", reference="Arayış", developers="Proqramçılar üçün", programming_guides="Proqramlaşdırma bələdçiləri", library_reference="Kitabxana arayışı", outdated="Bu səhifə tərcümə olunandan sonra ingilis səhifəsi dəyişib; tərcümə köhnəlmiş ola bilər.", source="Mənbə kodu", themes="Mövzular"),
    Language("uz", "Oʻzbekcha", False, "Mundarija", "Oʻrnatish", "Til", "Yordam", "Oldingi", "Keyingi",
             "Bu sahifa hali tarjima qilinmagan; u inglizcha koʻrsatilmoqda.",
             "Shrift", "Tizimning bir xil kenglikdagi shrifti", "VGA 8x16",
             guides="Qoʻllanmalar", reference="Maʼlumotnoma", developers="Dasturchilar uchun", programming_guides="Dasturlash qoʻllanmalari", library_reference="Kutubxona maʼlumotnomasi", outdated="Ushbu sahifa tarjima qilingandan keyin inglizcha sahifa oʻzgargan; tarjima eskirgan boʻlishi mumkin.", source="Manba kodi", themes="Mavzular"),
    Language("kk", "Қазақ тілі", False, "Мазмұны", "Орнату", "Тіл", "Анықтама", "Алдыңғы", "Келесі",
             "Бұл бет әлі аударылмаған; ол ағылшын тілінде көрсетіледі.",
             "Қаріп", "Жүйенің моноенді қарпі", "VGA 8x16",
             guides="Нұсқаулықтар", reference="Анықтамалық", developers="Әзірлеушілерге", programming_guides="Бағдарламалау нұсқаулықтары", library_reference="Кітапхана анықтамалығы", outdated="Бұл бет аударылғаннан кейін ағылшын беті өзгерді; аударма ескірген болуы мүмкін.", source="Бастапқы код", themes="Тақырыптар"),
    Language("ka", "ქართული", False, "სარჩევი", "ინსტალაცია", "ენა", "ცნობარი", "წინა", "შემდეგი",
             "ეს გვერდი ჯერ არ არის თარგმნილი; ნაჩვენებია ინგლისურად.",
             "შრიფტი", "სისტემის მონოსივრცული შრიფტი", "VGA 8x16",
             guides="სახელმძღვანელოები", reference="ბიბლიოთეკა", developers="დეველოპერებს", programming_guides="პროგრამირების სახელმძღვანელოები", library_reference="ბიბლიოთეკის ცნობარი", outdated="ინგლისური გვერდი შეიცვალა ამ გვერდის თარგმნის შემდეგ; თარგმანი შეიძლება მოძველებული იყოს.", source="წყარო კოდი", themes="თემები"),
    Language("hy", "Հայերեն", False, "Բովանդակություն", "Տեղադրում", "Լեզու", "Ուղեցույց", "Նախորդ", "Հաջորդ",
             "Այս էջը դեռ թարգմանված չէ. այն ցուցադրվում է անգլերենով։",
             "Տառատեսակ", "Համակարգի հավասարալայն տառատեսակը", "VGA 8x16",
             guides="Ձեռնարկներ", reference="Տեղեկատու", developers="Ծրագրավորողներին", programming_guides="Ծրագրավորման ձեռնարկներ", library_reference="Գրադարանի տեղեկատու", outdated="Անգլերեն էջը փոխվել է այս էջի թարգմանությունից հետո, ուստի այն կարող է հնացած լինել։", source="Ելակետային կոդ", themes="Թեմաներ"),
    Language("be", "Беларуская", False, "Змест", "Усталяванне", "Мова", "Дапамога", "Папярэдняя", "Наступная",
             "Гэтая старонка яшчэ не перакладзена; яна паказваецца па-англійску.",
             "Шрыфт", "Сістэмны монашырынны шрыфт", "VGA 8x16",
             guides="Кіраўніцтвы", reference="Даведнік", developers="Распрацоўшчыкам", programming_guides="Кіраўніцтвы па праграмаванні", library_reference="Даведнік па бібліятэцы", outdated="Англійская старонка змянілася пасля перакладу гэтай старонкі; пераклад можа быць састарэлым.", source="Зыходны код", themes="Тэмы"),
    Language("gl", "Galego", False, "Contido", "Instalación", "Idioma", "Axuda", "Anterior", "Seguinte",
             "Esta páxina aínda non está traducida; móstrase en inglés.",
             "Tipo de letra", "O tipo de letra de ancho fixo do sistema", "VGA 8x16",
             guides="Guías", reference="Referencia", developers="Desenvolvedores", programming_guides="Guías de programación", library_reference="Referencia da biblioteca", outdated="A páxina en inglés cambiou desde que se traduciu esta páxina; pode estar desactualizada.", source="Código fonte", themes="Temas"),
    Language("eu", "Euskara", False, "Aurkibidea", "Instalazioa", "Hizkuntza", "Laguntza", "Aurrekoa", "Hurrengoa",
             "Orri hau oraindik ez dago itzulita; ingelesez erakusten da.",
             "Letra-tipoa", "Sistemaren zabalera finkoko letra-tipoa", "VGA 8x16",
             guides="Gidak", reference="Erreferentzia", developers="Garatzaileentzat", programming_guides="Programazio-gidak", library_reference="Liburutegiaren erreferentzia", outdated="Ingelesezko orria aldatu egin da orri hau itzuli zenetik; baliteke zaharkituta egotea.", source="Iturburu-kodea", themes="Gaiak"),
    Language("sq", "Shqip", False, "Përmbajtja", "Instalimi", "Gjuha", "Ndihmë", "E mëparshmja", "E tjetra",
             "Kjo faqe ende nuk është përkthyer; shfaqet në anglisht.",
             "Shkronjat", "Shkronjat monospace të sistemit", "VGA 8x16",
             guides="Udhëzues", reference="Referenca", developers="Për zhvilluesit", programming_guides="Udhëzues programimi", library_reference="Referenca e bibliotekës", outdated="Faqja angleze ka ndryshuar që kur u përkthye kjo faqe; përkthimi mund të jetë i vjetëruar.", source="Kodi burim", themes="Temat"),
    Language("is", "Íslenska", False, "Efnisyfirlit", "Uppsetning", "Tungumál", "Hjálp", "Fyrri", "Næsta",
             "Þessi síða hefur ekki enn verið þýdd; hún birtist á ensku.",
             "Leturgerð", "Kerfisleturgerð með fastri breidd", "VGA 8x16",
             guides="Leiðarvísar", reference="Uppflettirit", developers="Fyrir forritara", programming_guides="Forritunarleiðarvísar", library_reference="Uppflettirit forritasafns", outdated="Enska síðan hefur breyst síðan þessi síða var þýdd; þýðingin gæti verið úrelt.", source="Frumkóði", themes="Þemu"),
    Language("mk", "Македонски", False, "Содржина", "Инсталација", "Јазик", "Помош", "Претходна", "Следна",
             "Оваа страница сѐ уште не е преведена; се прикажува на англиски.",
             "Фонт", "Системскиот моноширок фонт", "VGA 8x16",
             guides="Упатства", reference="Референца", developers="За развивачи", programming_guides="Упатства за програмирање", library_reference="Референца за библиотеката", outdated="Англиската страница е изменета откако оваа страница е преведена; преводот можеби е застарен.", source="Изворен код", themes="Теми"),
    Language("ky", "Кыргызча", False, "Мазмуну", "Орнотуу", "Тил", "Жардам", "Мурунку", "Кийинки",
             "Бул барак али которула элек; ал англисче көрсөтүлөт.",
             "Арип", "Тутумдун туурасы бирдей арибин", "VGA 8x16",
             guides="Колдонмолор", reference="Маалымдама", developers="Иштеп чыгуучуларга", programming_guides="Программалоо колдонмолору", library_reference="Китепкананын маалымдамасы", outdated="Бул барак которулгандан кийин англисче барак өзгөрдү; котормо эскирген болушу мүмкүн.", source="Баштапкы код", themes="Темалар"),
    Language("tk", "Türkmençe", False, "Mazmuny", "Gurnama", "Dil", "Kömek", "Öňki", "Indiki",
             "Bu sahypa entek terjime edilmedi; ol iňlisçe görkezilýär.",
             "Şrift", "Ulgamyň deň giňlikli şrifti", "VGA 8x16",
             guides="Gollanmalar", reference="Salgylanma", developers="Programmistler üçin", programming_guides="Programmirleme gollanmalary", library_reference="Kitaphana salgylanmasy", outdated="Bu sahypa terjime edilenden soň iňlis sahypasy üýtgedi; terjime köne bolup biler.", source="Çeşme kody", themes="Temalar"),
    Language("tg", "Тоҷикӣ", False, "Мундариҷа", "Насб", "Забон", "Ёрӣ", "Пешина", "Баъдӣ",
             "Ин саҳифа ҳанӯз тарҷума нашудааст; он бо забони англисӣ нишон дода мешавад.",
             "Ҳарф", "Ҳарфи яклухти системавӣ", "VGA 8x16",
             guides="Роҳнамоҳо", reference="Маълумотнома", developers="Барои барномасозон", programming_guides="Роҳнамоҳои барномасозӣ", library_reference="Маълумотномаи китобхона", outdated="Саҳифаи англисӣ пас аз тарҷумаи ин саҳифа тағйир ёфтааст; тарҷума шояд кӯҳна бошад.", source="Коди манбаъ", themes="Мавзӯъҳо"),
    Language("mn", "Монгол", False, "Агуулга", "Суулгах", "Хэл", "Тусламж", "Өмнөх", "Дараах",
             "Энэ хуудас хараахан орчуулагдаагүй байна; англиар харуулж байна.",
             "Фонт", "Системийн тогтмол өргөнтэй фонт", "VGA 8x16",
             guides="Гарын авлага", reference="Лавлах", developers="Хөгжүүлэгчдэд", programming_guides="Програмчлалын гарын авлага", library_reference="Сангийн лавлах", outdated="Энэ хуудсыг орчуулсны дараа англи хуудас өөрчлөгдсөн; орчуулга хуучирсан байж магадгүй.", source="Эх код", themes="Загварууд"),
    Language("ku", "Kurdî", False, "Naverok", "Sazkirin", "Ziman", "Alîkarî", "Berê", "Paşê",
             "Ev rûpel hê nehatiye wergerandin; bi îngilîzî tê nîşandan.",
             "Font", "Fonta pergalê ya bi firehiya sabît", "VGA 8x16",
             guides="Rêber", reference="Referans", developers="Ji bo pêşdebiran", programming_guides="Rêberên bernamesaziyê", library_reference="Referansa pirtûkxaneyê", outdated="Piştî wergerandina vê rûpelê, rûpela îngilîzî hatiye guhertin; dibe ku werger ne rojane be.", source="Koda çavkaniyê", themes="Rûkar"),
    Language("ne", "नेपाली", False, "सामग्री", "स्थापना", "भाषा", "मद्दत", "अघिल्लो", "अर्को",
             "यो पृष्ठ अझै अनुवाद गरिएको छैन; यो अङ्ग्रेजीमा देखाइएको छ।",
             "फन्ट", "प्रणालीको मोनोस्पेस फन्ट", "VGA 8x16",
             guides="गाइड", reference="सन्दर्भ", developers="विकासकर्ताहरूका लागि", programming_guides="प्रोग्रामिङ गाइड", library_reference="लाइब्रेरी सन्दर्भ", outdated="यो पृष्ठ अनुवाद भएपछि अङ्ग्रेजी पृष्ठ बदलिएको छ; यो पुरानो हुन सक्छ।", source="स्रोत कोड", themes="थिमहरू"),
    Language("fa_AF", "دری", True, "فهرست", "نصب", "زبان", "راهنما", "قبلی", "بعدی",
             "این صفحه هنوز ترجمه نشده است؛ به انگلیسی نمایش داده می‌شود.",
             "قلم", "قلم هم‌عرض سیستم", "VGA 8x16",
             guides="راهنماها", reference="مرجع", developers="برای برنامه‌نویسان", programming_guides="راهنماهای برنامه‌نویسی", library_reference="مرجع کتابخانه", outdated="صفحهٔ انگلیسی پس از ترجمهٔ این صفحه تغییر کرده است؛ ممکن است این ترجمه قدیمی باشد.", source="کد منبع", themes="پوسته‌ها"),
    Language("ltg", "Latgaļu", False, "Saturs", "Instalešona", "Volūda", "Paleigs", "Īprīkšejais", "Nuokamais",
             "Itei lopa vāl nav puorvārsta; tei ir radzama angliski.",
             "Fonts", "Sistēmys vīnplatuma fonts", "VGA 8x16",
             guides="Ceļveži", reference="Rūkysgruomota", developers="Izstruoduotuojim", programming_guides="Programēšonys ceļveži", library_reference="Bibliotekys rūkysgruomota", outdated="Anglīšu lopa ir maineita piec tuo, kai itei lopa puortulkuota; jei var byut nūvacuojuse.", source="Pyrmkods", themes="Temys"),
]
BY_CODE = {language.code: language for language in LANGUAGES}
ENGLISH = BY_CODE["en"]

#: The favicon's files in ``static/``, written by ``favicon.py`` and copied into ``assets/``.
FAVICONS = ("favicon.svg", "favicon.ico", "apple-touch-icon.png")

#: Directories the site once wrote at the top of its tree and no longer does: the
#: languages' before they were kebab-cased (2026-12-22).  Named among
#: :data:`OWN_NAMES`, so a publish removes them rather than keeping a stranger's.
RETIRED_NAMES = ("fa_AF", "zh_TW")

#: The names the website writes at the top of its tree: what a publish on
#: gh-pages replaces, every other name there being the repositories'.  Both
#: tools/website/publish-gh-pages.sh and the release workflow ask for them
#: (--own-names), so a language added here is never taken for a stranger's.
OWN_NAMES = ("index.html", "404.html", "favicon.ico", "install", "assets", "docs", "dev",
             *(language.directory for language in LANGUAGES), *RETIRED_NAMES, "sitemap.xml", "robots.txt", MARKER)

#: A key as the key bar and the menus caption it, which a page writes in inline
#: code: shown as a key cap rather than as code.
KEY = re.compile(
    r"^(?:(?:Ctrl|Alt|Shift)\+)*"
    r"(?:F\d{1,2}|Tab|Enter|Esc|Ins|Del|Home|End|PgUp|PgDn|Space|Backspace|Up|Down|Left|Right|Gray [-+*/])$"
    r"|^(?:(?:Ctrl|Alt|Shift)\+)+.$"
)

#: Navigator's own languages, which a code block of the developer
#: documentation names and Pygments does not know.
OWN_LEXERS = {alias: lexer for lexer in (NmlLexer, NssLexer) for alias in lexer.aliases}

_SVG_SIZE = re.compile(rb'<svg[^>]*?\swidth="(\d+)"[^>]*?\sheight="(\d+)"')
_COMMENT = re.compile(r"<!--.*?-->", re.S)
_SCHEME = re.compile(r"^[a-z][a-z0-9+.-]*:", re.I)


# -- the palette -----------------------------------------------------------------------------------------------

_COLOUR_NAMES = {
    name.lower(): getattr(_style, name)
    for name in ("BLACK", "RED", "GREEN", "BROWN", "BLUE", "MAGENTA", "CYAN", "LIGHT_GRAY", "DARK_GRAY",
                 "LIGHT_RED", "LIGHT_GREEN", "YELLOW", "LIGHT_BLUE", "LIGHT_MAGENTA", "LIGHT_CYAN", "WHITE")
}


def palette_css(sheet: Path = PALETTE) -> str:
    """Every colour *sheet* defines as a CSS custom property: ``$panel-bg:
    dark_gray`` becomes ``--panel-bg: #555555``, a name meaning the value the
    VGA's DAC held (``VGA_PALETTE``), as the screenshots paint it."""
    raw = variables_in(sheet.read_text(encoding="utf-8"))
    lines = [f"/* Generated by tools/website/build.py from {sheet.relative_to(ROOT)}; do not edit. */", ":root {"]
    for name in raw:
        value, seen = raw[name], {name}
        while value.startswith("$") and value[1:] in raw and value[1:] not in seen:
            seen.add(value[1:])
            value = raw[value[1:]]
        value = value.strip().lower()
        if re.fullmatch(r"#[0-9a-f]{6}", value):
            colour = value
        elif value in _COLOUR_NAMES:
            r, g, b = VGA_PALETTE[_COLOUR_NAMES[value]]
            colour = f"#{r:02x}{g:02x}{b:02x}"
        else:
            continue
        lines.append(f"  --{name}: {colour};")
    lines.append("}")
    return "\n".join(lines) + "\n"


# -- pages -----------------------------------------------------------------------------------------------------

@dataclass
class Page:
    """One page of the site: where its Markdown comes from and where its HTML goes, and once
    rendered its title, body and anchors."""

    language: Language
    name: PurePosixPath  # the page under docs/CODE/, or under pages/ for the site's own
    source: Path
    out: PurePosixPath  # where it is written, under the site
    fallback: bool = False  # English text standing in for a missing translation
    site: bool = False  # one of the site's own pages (pages/), not Help's
    dev: bool = False  # the developer documentation (devdocs/), not Help's
    docs: Path = DOCS  # the directory of languages its pictures are under: docs/, or a plugin's docs/
    prefix: str = ""  # a plugin's page: ``plugin-ID``, the directory it is written under
    outdated: bool = False  # a translated guide whose English page has changed since
    theme: bool = False  # the theme gallery or a theme's page (theme_pages.py), not Markdown
    title: str = ""
    body: str = ""
    anchors: list[str] = field(default_factory=list)


def out_of(language: Language, name: PurePosixPath) -> PurePosixPath:
    """Where Help's page *name* of *language* is written: ``README.md`` is the
    directory's ``index.html``, any other ``x.md`` is ``x.html``."""
    stem = "index" if name.name == "README.md" else name.stem
    return PurePosixPath(language.directory) / name.parent / f"{stem}.html"


def relative(target: PurePosixPath | str, page: PurePosixPath) -> str:
    """*target*, a path under the site's root, as a link from the page written at *page*."""
    target = str(target)
    directory = str(page.parent) if str(page.parent) != "." else ""
    result = os.path.relpath(target or ".", directory or ".")
    if target.endswith("/") and not result.endswith("/"):
        result += "/"
    return result


def help_pages(language: Language) -> list[Page]:
    """Every page of Help in *language*: English's tree, a page the
    translation lacks standing in English -- then each of Navigator's own
    plugins' manuals, under ``plugin-ID/`` (``plugin-ID/README.md``: F1 names it
    ``plugin_ID/README.md`` once the plugin is installed, an identifier rather
    than a URL, which is kebab-case)."""
    english = DOCS / "en"
    pages = []
    for source in sorted(english.rglob("*.md")):
        name = PurePosixPath(source.relative_to(english).as_posix())
        own = DOCS / language.code / name
        pages.append(Page(language, name, own if own.is_file() else source, out_of(language, name),
                          fallback=not own.is_file()))
    for prefix, docs in plugin_docs():
        for source in sorted((docs / "en").rglob("*.md")):
            inner = PurePosixPath(source.relative_to(docs / "en").as_posix())
            name = PurePosixPath(prefix) / inner
            own = docs / language.code / inner
            pages.append(Page(language, name, own if own.is_file() else source, out_of(language, name),
                              fallback=not own.is_file(), docs=docs, prefix=prefix))
    return pages


def plugin_docs() -> list[tuple[str, Path]]:
    """``(plugin-ID, docs directory)`` of every plugin in ``plugins/`` with an English manual, by id:
    ``plugin-ID`` is the directory its pages are written under, kebab-case as every URL is."""
    found = []
    for docs in sorted(PLUGINS.glob("*/navigator_plugin_*/docs")):
        if (docs / "en" / "README.md").is_file():
            found.append((f"plugin-{docs.parent.name.removeprefix('navigator_plugin_')}", docs))
    return found


def dev_out(name: PurePosixPath) -> PurePosixPath:
    """Where the developer documentation's page *name* (under ``devdocs/``) is written: a
    directory's ``README.md`` is its ``index.html``, so a module named ``index``
    (``navigator.lib.plugins.index``) is ``index-module.html`` beside it."""
    stem = "index" if name.name == "README.md" else "index-module" if name.stem == "index" else name.stem
    if len(name.parts) > 2 and name.parts[0] == "guides":  # a language's guides: its kebab-cased directory
        name = PurePosixPath("guides", theme_pages.site_directory(name.parts[1]), *name.parts[2:])
    return DEV / name.parent / f"{stem}.html"


def reference_rank(name: PurePosixPath) -> int:
    """Where the reference package *name* (a path under ``devdocs/``) is in
    :data:`REFERENCE_ORDER`; one not listed comes after those that are."""
    parts = name.parts
    package = parts[1] if len(parts) > 2 and parts[0] == "reference" else ""
    return REFERENCE_ORDER.index(package) if package in REFERENCE_ORDER else len(REFERENCE_ORDER)


def dev_pages() -> list[Page]:
    """The pages of ``devdocs/`` that exist once, in English: the index, then
    the reference, its packages as :data:`REFERENCE_ORDER` has them and the
    modules in each by name."""
    def key(source: Path) -> tuple[int, int, str]:
        name = source.relative_to(DEVDOCS)
        # A package's README.md comes before the modules in it, as the module's name does.
        path = name.parent.as_posix() if name.name == "README.md" else name.with_suffix("").as_posix()
        return (0 if len(name.parts) == 1 else 1), reference_rank(name), path
    pages = []
    sources = [DEVDOCS / "README.md", *(DEVDOCS / "reference").rglob("*.md")]
    for source in sorted(sources, key=key):
        name = PurePosixPath(source.relative_to(DEVDOCS).as_posix())
        pages.append(Page(ENGLISH, name, source, dev_out(name), dev=True))
    return pages


def guide_pages(language: Language) -> list[Page]:
    """The programming guides in *language*, in their order: its translation of
    each, or English's standing in (``fallback``), a translation whose English
    has changed since marked ``outdated``."""
    english = dev_guides.ENGLISH
    pages = []
    for source in sorted(english.glob("*.md"), key=lambda p: (p.name != "README.md", p.name)):
        name = PurePosixPath("guides", language.code, source.name)
        own = dev_guides.GUIDES / language.code / source.name
        translated = language.code != "en" and own.is_file()
        pages.append(Page(language, name, own if translated else source, dev_out(name), dev=True,
                          fallback=language.code != "en" and not translated,
                          outdated=translated and dev_guides.recorded(own) != dev_guides.source_hash(source)))
    return pages


_SHOWROOM_LINK = re.compile(r"^- \[[^]]+\]\(([\w-]+\.md)\)", re.M)


def widget_pages(language: Language) -> list[Page]:
    """The widget showroom (``devdocs/guides/CODE/widgets/``) in *language*: its
    index, then the widgets in English's index's order, each translated or English
    standing in, as :func:`guide_pages` has them."""
    directory = dev_guides.ENGLISH / "widgets"
    index = directory / "README.md"
    if not index.is_file():
        return []
    names = ["README.md", *_SHOWROOM_LINK.findall(index.read_text(encoding="utf-8"))]
    names += sorted(path.name for path in directory.glob("*.md") if path.name not in names)
    pages = []
    for file in names:
        source = directory / file
        if not source.is_file():
            continue
        name = PurePosixPath("guides", language.code, "widgets", file)
        own = dev_guides.GUIDES / language.code / "widgets" / file
        translated = language.code != "en" and own.is_file()
        pages.append(Page(language, name, own if translated else source, dev_out(name), dev=True,
                          fallback=language.code != "en" and not translated,
                          outdated=translated and dev_guides.recorded(own) != dev_guides.source_hash(source)))
    return pages


_SHOWROOM_GROUP = re.compile(r"^## (.+)$")


def widget_groups(language: Language, widgets: list[Page]) -> list[tuple[str | None, list[Page]]]:
    """The showroom's *widgets* (its index first) as its index groups them: each
    ``##`` section of *language*'s index (English's standing in) is a group, its
    caption that heading, its pages the ones its list links to. A page no section
    links to comes last, in a group of no caption."""
    index = dev_guides.GUIDES / language.code / "widgets" / "README.md"
    if not index.is_file():
        index = dev_guides.ENGLISH / "widgets" / "README.md"
    by_file = {page.name.name: page for page in widgets[1:]}
    groups: list[tuple[str | None, list[Page]]] = []
    for line in _COMMENT.sub("", index.read_text(encoding="utf-8")).splitlines():
        heading = _SHOWROOM_GROUP.match(line)
        if heading:
            groups.append((heading.group(1).strip(), []))
            continue
        link = _SHOWROOM_LINK.match(line)
        if link and groups and link.group(1) in by_file:
            groups[-1][1].append(by_file.pop(link.group(1)))
    groups = [(caption, items) for caption, items in groups if items]
    rest = [page for page in widgets[1:] if page.name.name in by_file]
    return groups + ([(None, rest)] if rest else [])


@dataclass
class Contents:
    """The *Contents* section of a language's ``README.md``: groups of pages, as the tree shows them."""
    title: str
    groups: list[tuple[str | None, list[tuple[str, str]]]]  # (group caption, [(page caption, page.md)])


def parser() -> MarkdownIt:
    """Help's Markdown: CommonMark, GFM tables and strikethrough, no raw HTML."""
    return MarkdownIt("commonmark", {"html": False}).enable(["table", "strikethrough"])


def text_of(inline: Token) -> str:
    """What an inline token reads as, markup gone."""
    parts = []
    for child in inline.children or ():
        if child.type in ("text", "code_inline"):
            parts.append(child.content)
        elif child.type in ("softbreak", "hardbreak"):
            parts.append(" ")
    return "".join(parts)


def contents_of(language: Language) -> Contents:
    """The contents page's last section, read as groups: a paragraph is a
    group's caption, the list after it its pages; a list with no paragraph
    before it holds pages of no group."""
    source = DOCS / language.code / "README.md"
    if not source.is_file():
        source = DOCS / "en" / "README.md"
    tokens = parser().parse(_COMMENT.sub("", source.read_text(encoding="utf-8")))
    title = next(text_of(tokens[i + 1]) for i, t in enumerate(tokens) if t.type == "heading_open" and t.tag == "h1")
    last = max(i for i, t in enumerate(tokens) if t.type == "heading_open" and t.tag == "h2")
    groups: list[tuple[str | None, list[tuple[str, str]]]] = []
    caption: str | None = None
    depth = 0
    i = tokens.index(next(t for t in tokens[last:] if t.type == "heading_close"), last) + 1
    while i < len(tokens):
        token = tokens[i]
        if token.type == "paragraph_open" and depth == 0:
            caption = text_of(tokens[i + 1]).rstrip().rstrip(":：").strip()
        elif token.type == "bullet_list_open":
            if depth == 0:
                groups.append((caption, []))
                caption = None
            depth += 1
        elif token.type == "bullet_list_close":
            depth -= 1
        elif token.type == "inline" and depth == 1 and tokens[i - 1].type == "paragraph_open":
            children = token.children or []
            for k, child in enumerate(children):
                if child.type == "link_open":
                    href = child.attrGet("href") or ""
                    words = []
                    for inner in children[k + 1:]:
                        if inner.type == "link_close":
                            break
                        words.append(inner.content)
                    groups[-1][1].append(("".join(words), unquote(href)))
                    break
        i += 1
    plugins = plugin_contents(language)
    if plugins:
        # Captioned as the contents page calls its own Plugins page.
        caption = next((text for _, items in groups for text, href in items if href.partition("#")[0] == "plugins.md"),
                       "Plugins")
        groups.append((caption, plugins))
    return Contents(title, groups)


def plugin_contents(language: Language) -> list[tuple[str, str]]:
    """Navigator's own plugins' manuals as the contents lists them: each one's title (its
    ``README.md``'s heading, in *language* where translated), sorted by it."""
    items = []
    for prefix, docs in plugin_docs():
        source = docs / language.code / "README.md"
        if not source.is_file():
            source = docs / "en" / "README.md"
        tokens = parser().parse(_COMMENT.sub("", source.read_text(encoding="utf-8")))
        title = next((text_of(tokens[i + 1]) for i, t in enumerate(tokens) if t.type == "heading_open" and t.tag == "h1"),
                     prefix)
        items.append((title, f"{prefix}/README.md"))
    return sorted(items, key=lambda item: item[0].casefold())


def order_of(language: Language, pages: list[Page]) -> list[Page]:
    """*pages* in the contents' order: the contents page, then each page as
    it is listed, then any page no list names."""
    by_name = {str(page.name): page for page in pages}
    ordered = [by_name["README.md"]]
    for _, items in contents_of(language).groups:
        for _, href in items:
            page = by_name.get(href.partition("#")[0])
            if page is not None and page not in ordered:
                ordered.append(page)
    return ordered + [page for page in pages if page not in ordered]


# -- rendering -------------------------------------------------------------------------------------------------

@dataclass
class Env:
    """What the render rules share while one page is rendered: the page, the assets it links, and
    the heading anchors used so far."""

    page: Page
    assets: set[tuple[Path, PurePosixPath]]  # (file on disk, where it goes in the site)
    taken: dict[str, int] = field(default_factory=dict)


def rewrite(href: str, env: Env, *, image: bool = False) -> str:
    """A link or a picture of the page, as the site's file it names, relative to the page."""
    page = env.page
    if _SCHEME.match(href) or href.startswith("#"):
        return href
    path, hash_, anchor = href.partition("#")
    path = unquote(path)
    if path.startswith("/"):  # a site page's link from the site's root
        target = PurePosixPath(path.lstrip("/"))
        if image:
            env.assets.add((HERE / "static" / target.relative_to("assets") if target.parts[0] == "assets"
                            else ROOT / target, target))
        return quote(relative(str(target) + ("/" if path.endswith("/") else ""), page.out)) + hash_ + anchor
    if page.dev:  # devdocs/: its own pages, or a file of the repository on GitHub
        # Resolved from where the page stands, not where its text came from: an
        # English guide standing in for a translation links to that language's pages.
        source = ((DEVDOCS / page.name).parent / path).resolve()
        if source.is_relative_to(DEVDOCS) and source.suffix == ".md":
            name = PurePosixPath(source.relative_to(DEVDOCS).as_posix())
            if anchor and name.parts[0] == "guides" and name.parts[1] != "en":
                anchor = guide_anchor(name, anchor)
            return quote(relative(dev_out(name), page.out)) + hash_ + anchor
        return f"{GITHUB}/blob/master/{source.relative_to(ROOT).as_posix()}" + hash_ + anchor
    if page.site:
        raise ValueError(f"{page.source}: link {href!r} should start with / (the site's root)")
    if path.endswith(".md"):  # another page of Help, in the page's own language
        target = out_of(page.language, (page.name.parent / path))
        target = PurePosixPath(os.path.normpath(target))
        return quote(relative(target, page.out)) + hash_ + anchor
    # a picture or a file: where the page's text came from, English for a fallback
    source = (page.source.parent / path).resolve()
    target = PurePosixPath(source.relative_to(page.docs).as_posix())
    target = PurePosixPath(theme_pages.site_directory(target.parts[0]), *target.parts[1:])  # the language's
    if page.prefix:  # a plugin's: beside its pages, under the language's directory
        target = PurePosixPath(target.parts[0], page.prefix, *target.parts[1:])
    env.assets.add((source, target))
    return quote(relative(target, page.out)) + hash_ + anchor


def guide_anchor(name: PurePosixPath, anchor: str) -> str:
    """*anchor*, an English heading's, as the translated guide *name* has it in
    the same place -- or as it is, where the page is English's standing in."""
    own = dev_guides.GUIDES / PurePosixPath(*name.parts[1:])
    english = dev_guides.ENGLISH / PurePosixPath(*name.parts[2:])
    if not own.is_file() or not english.is_file():
        return anchor
    translated = dev_guides.headings(own)
    if anchor in translated:
        return anchor
    return help_pages_aliases(dev_guides.headings(english), translated).get(anchor, anchor)


def _asset_on_disk(href: str, env: Env) -> Path | None:
    """The file a picture's *href* names, already collected by an earlier mention."""
    path = unquote(href.partition("#")[0])
    if _SCHEME.match(path):
        return None
    if path.startswith("/"):
        target = PurePosixPath(path.lstrip("/"))
        return HERE / "static" / target.relative_to("assets") if target.parts[0] == "assets" else ROOT / target
    return (env.page.source.parent / path).resolve()


def _heading_open(self, tokens, idx, options, env: Env):
    token = tokens[idx]
    anchor = slug(text_of(tokens[idx + 1]), env.taken)
    env.page.anchors.append(anchor)
    return f'<{token.tag} id="{html.escape(anchor)}">'


def _heading_close(self, tokens, idx, options, env: Env):
    anchor = env.page.anchors[-1]
    return f'<a class="anchor" href="#{quote(anchor)}" aria-hidden="true">§</a></{tokens[idx].tag}>\n'


def _link_open(self, tokens, idx, options, env: Env):
    token = tokens[idx]
    href = token.attrGet("href") or ""
    token.attrSet("href", rewrite(href, env))
    if _SCHEME.match(href) and not href.startswith("mailto:"):
        token.attrSet("rel", "noopener")
        token.attrSet("class", "external")
    return self.renderToken(tokens, idx, options, env)


_SVG_OPEN = re.compile(r"<svg\b([^>]*)>")


def inline_svg(disk: Path, alt: str) -> str:
    """A screenshot from ``tools/screenshot.py``, written into the page rather
    than linked: an ``<img>``'s SVG is a sealed document, which the page's
    stylesheet cannot reach and which may not load the page's fonts, so only an
    inline one follows the Font menu (``site.css``, ``svg.shot``).  Its cells
    stay where ``textLength`` pins them whatever the font.  It is labelled with
    the alt text, as an image, and carries its width for the stylesheet to
    scale it with the text's cell (``--w``)."""
    text = _COMMENT.sub("", disk.read_text(encoding="utf-8"))
    opening = _SVG_OPEN.search(text)
    if opening is None:
        raise ValueError(f"{disk}: no <svg> element")
    found = _SVG_SIZE.search(opening.group(0).encode())
    width = found.group(1).decode() if found else "0"
    label = html.escape(alt)
    tag = (f'<svg{opening.group(1)} class="shot" role="img" aria-label="{label}" style="--w: {width}"'
           f' preserveAspectRatio="xMinYMin meet"><title>{label}</title>')
    return text[:opening.start()] + tag + text[opening.end():].rstrip() + "\n"


def _image(self, tokens, idx, options, env: Env):
    token = tokens[idx]
    source = token.attrGet("src") or ""
    alt = self.renderInlineAsText(token.children or [], options, env)
    if not alt.strip():
        raise ValueError(f"{env.page.source}: a picture without alt text: {source}")
    disk = _asset_on_disk(source, env)
    if disk is not None and disk.suffix == ".svg":
        if not disk.is_file():
            raise FileNotFoundError(f"{env.page.source}: {source} is missing")
        return inline_svg(disk, alt)
    src = rewrite(source, env, image=True)
    return f'<img src="{html.escape(src)}" alt="{html.escape(alt)}" loading="lazy" decoding="async">'


def _fence(self, tokens, idx, options, env: Env):
    token = tokens[idx]
    language = (token.info or "").strip().split()[0] if token.info else ""
    try:
        lexer = (OWN_LEXERS[language]() if language in OWN_LEXERS
                 else get_lexer_by_name(language) if language else None)
    except ClassNotFound:
        lexer = None
    if lexer is None:
        code = html.escape(token.content)
    else:
        code = highlight(token.content, lexer, HtmlFormatter(nowrap=True))
    return f'<pre class="code" dir="ltr"><code>{code}</code></pre>\n'


def _code_inline(self, tokens, idx, options, env: Env):
    content = tokens[idx].content
    if KEY.match(content):
        return f"<kbd>{html.escape(content)}</kbd>"
    return f"<code>{html.escape(content)}</code>"


def _table_open(self, tokens, idx, options, env: Env):
    return '<div class="table">' + self.renderToken(tokens, idx, options, env)


def _table_close(self, tokens, idx, options, env: Env):
    return self.renderToken(tokens, idx, options, env) + "</div>\n"


def renderer() -> MarkdownIt:
    """Help's Markdown parser with the site's own render rules for headings, links, pictures, code
    and tables."""
    md = parser()
    for name, rule in (("heading_open", _heading_open), ("heading_close", _heading_close),
                       ("link_open", _link_open), ("image", _image), ("fence", _fence),
                       ("code_block", _fence), ("code_inline", _code_inline),
                       ("table_open", _table_open), ("table_close", _table_close)):
        md.add_render_rule(name, rule)
    return md


def render(page: Page, assets: set[tuple[Path, PurePosixPath]], languages: list[Language] | None = None) -> None:
    """Fill *page*'s title and body.  The first ``#`` heading is the window's
    title, so it is taken out of the body (its anchor is still the title's)."""
    md = renderer()
    env = Env(page, assets)
    text = _COMMENT.sub("", page.source.read_text(encoding="utf-8"))
    if languages is not None:  # a site page's list of the manual's languages: the ones built
        text = text.replace("{{languages}}", "\n".join(
            f"- [{language.name}](/{language.directory}/index.html)" for language in languages))
    tokens = md.parse(text)
    for i, token in enumerate(tokens):
        if token.type == "heading_open" and token.tag == "h1":
            page.title = text_of(tokens[i + 1])
            page.anchors.append(slug(page.title, env.taken))
            del tokens[i:i + 3]
            break
    page.body = md.renderer.render(tokens, md.options, env)


# -- the frame around a page -----------------------------------------------------------------------------------

TEMPLATE = string.Template((HERE / "template.html").read_text(encoding="utf-8"))


def hot(caption: str) -> str:
    """A menu caption with its first letter in the hot-key colour, as DN's menu bar paints it."""
    return f'<span class="hot">{html.escape(caption[:1])}</span>{html.escape(caption[1:])}'


def group_row(prefix: str, caption: str, identifier: str) -> str:
    """A tree's group as a collapsible branch, drawn as TreeView's ``[+]``/``[-]``:
    a button naming *identifier*, which the rows under it carry as ``data-in``.
    It is open in the HTML, so the tree is whole without a script; ``site.js``
    closes every group the current page is not in and opens and closes one on a
    click."""
    return (f'<li class="group"><span class="lines" aria-hidden="true">{html.escape(prefix)}</span>'
            f'<button type="button" class="label toggle" aria-expanded="true" '
            f'data-group="{identifier}"><span class="mark">[-]</span> {html.escape(caption)}</button></li>')


def tree_html(language: Language, current: Page | None, pages: dict[str, Page],
              here: PurePosixPath | None = None) -> str:
    """The contents as a tree, drawn as ``DirectoryTree`` draws one: each
    row's connectors written out, the page shown open to its sections."""
    contents = contents_of(language)
    rows: list[str] = []
    here = here or (current.out if current else PurePosixPath(language.directory) / "index.html")

    member = ""  # the group the rows being written belong to: ' data-in="ID"', or none

    def row(prefix: str, caption: str, href: str | None, kind: str, selected: bool = False) -> None:
        classes = kind + (" selected" if selected else "")
        if language.rtl:  # a mirrored screen draws the connectors mirrored (navkit-bidi's FLIP)
            prefix = prefix.translate(_MIRRORED)
        lines = f'<span class="lines" aria-hidden="true">{html.escape(prefix)}</span>'
        if href is None:
            label = f'<span class="label">{html.escape(caption)}</span>'
        else:
            current_attribute = ' aria-current="page"' if selected else ""
            label = f'<a class="label" href="{html.escape(href)}"{current_attribute}>{html.escape(caption)}</a>'
        rows.append(f'<li class="{classes}"{member}>{lines}{label}</li>')

    readme = pages["README.md"]
    row("", contents.title, relative(readme.out, here), "root", current is readme)

    def page_rows(prefix: str, last: bool, caption: str, href: str) -> None:
        name = href.partition("#")[0]
        page = pages.get(name)
        if page is None:
            return
        open_ = current is page
        row(prefix + ("└─" if last else "├─"), caption, relative(page.out, here), "page", open_)
        if open_:
            sections = [(anchor, text) for anchor, text in page_sections(page)]
            for k, (anchor, text) in enumerate(sections):
                row(prefix + ("  " if last else "│ ") + ("└─" if k == len(sections) - 1 else "├─"), text,
                    "#" + quote(anchor), "section")

    groups = contents.groups
    for g, (caption, items) in enumerate(groups):
        last_group = g == len(groups) - 1
        if caption is None:
            for k, (title, href) in enumerate(items):
                page_rows("", last_group and k == len(items) - 1, title, href)
            continue
        prefix = "└─" if last_group else "├─"
        rows.append(group_row(prefix.translate(_MIRRORED) if language.rtl else prefix, caption, f"contents-{g}"))
        inner = "  " if last_group else "│ "
        member = f' data-in="contents-{g}"'
        for k, (title, href) in enumerate(items):
            page_rows(inner, k == len(items) - 1, title, href)
        member = ""
    return "\n".join(rows)


def dev_children(pages: dict[str, Page]) -> dict[PurePosixPath, list[tuple[PurePosixPath, Page]]]:
    """Each directory of the reference: (the module or package, its page) under it, by name --
    the top level's packages as :data:`REFERENCE_ORDER` has them."""
    kids: dict[PurePosixPath, list[tuple[PurePosixPath, Page]]] = {}
    for name, page in pages.items():
        path = PurePosixPath(name)
        if path.name == "README.md":
            if path.parent != PurePosixPath("."):
                kids.setdefault(path.parent.parent, []).append((path.parent, page))
        else:
            kids.setdefault(path.parent, []).append((path.with_suffix(""), page))
    for directory, items in kids.items():
        if directory == PurePosixPath("reference"):
            items.sort(key=lambda item: (reference_rank(item[0] / "README.md"), item[0].name))
        else:
            items.sort(key=lambda item: item[0].name)
    return kids


def dev_tree_html(current: Page, pages: dict[str, Page], guides: list[Page],
                  kids: dict[PurePosixPath, list[tuple[PurePosixPath, Page]]] | None = None,
                  widgets: list[Page] | None = None) -> str:
    """The developer documentation's contents as a tree, in *current*'s
    language: its *guides* always listed, the widget showroom (*widgets*, its
    index first) after them and opened on one of its pages, the reference
    (English) opened down to the current page's package."""
    kids = dev_children(pages) if kids is None else kids
    language = current.language
    rows: list[str] = []
    here = current.out
    member = ""  # the groups (showroom, reference packages) the rows being written are in: ' data-in="ID ..."', or none

    def row(prefix: str, caption: str, page: Page, kind: str) -> None:
        selected = page is current
        classes = kind + (" selected" if selected else "")
        attribute = ' aria-current="page"' if selected else ""
        if language.rtl:
            prefix = prefix.translate(_MIRRORED)
        rows.append(f'<li class="{classes}"{member}><span class="lines" aria-hidden="true">{html.escape(prefix)}</span>'
                    f'<a class="label" href="{html.escape(relative(page.out, here))}"{attribute}>'
                    f'{html.escape(caption)}</a></li>')

    def group(prefix: str, caption: str, identifier: str) -> None:
        if language.rtl:
            prefix = prefix.translate(_MIRRORED)
        rows.append(group_row(prefix, caption, identifier))

    def sections(prefix: str, page: Page) -> None:
        found = page_sections(page) if page is current else []
        for k, (anchor, text) in enumerate(found):
            last = k == len(found) - 1
            lines = prefix + ("└─" if last else "├─")
            if language.rtl:
                lines = lines.translate(_MIRRORED)
            rows.append(f'<li class="section"{member}><span class="lines" aria-hidden="true">'
                        f'{html.escape(lines)}</span>'
                        f'<a class="label" href="#{html.escape(quote(anchor))}">{html.escape(text)}</a></li>')

    row("", language.developers, pages["README.md"], "root")
    index, chapters = guides[0], guides[1:]
    row("├─", language.programming_guides, index, "page")
    showroom = widgets[0] if widgets else None
    for k, page in enumerate([*chapters, *([showroom] if showroom else [])]):
        last = k == len(chapters) - (0 if showroom else 1)
        row("│ " + ("└─" if last else "├─"), page.title, page, "page")
        if page is showroom:
            if current in widgets:
                inside = "│ " + ("  " if last else "│ ")
                groups = widget_groups(language, widgets)
                for g, (caption, items) in enumerate(groups):
                    last_group = g == len(groups) - 1
                    prefix = inside
                    if caption is not None:
                        group(inside + ("└─" if last_group else "├─"), caption, f"showroom-{g}")
                        prefix = inside + ("  " if last_group else "│ ")
                        member = f' data-in="showroom-{g}"'
                    for j, widget in enumerate(items):
                        end = j == len(items) - 1 and (caption is not None or last_group)
                        row(prefix + ("└─" if end else "├─"), widget.title, widget, "page")
                        sections(prefix + ("  " if end else "│ "), widget)
                    member = ""
        else:
            sections("│ " + ("  " if last else "│ "), page)

    def package_row(prefix: str, caption: str, page: Page, identifier: str | None) -> None:
        # A package is a branch, as TreeView's [+]/[-]: an open one (the current
        # page's, and those above it: only they are written out, since every
        # package's modules on every page would be hundreds of rows a page) has a
        # button folding its rows away; a closed one's [+] is part of its link,
        # which opens it.
        selected = page is current
        classes = "page" + (" selected" if selected else "")
        attribute = ' aria-current="page"' if selected else ""
        if language.rtl:
            prefix = prefix.translate(_MIRRORED)
        href = html.escape(relative(page.out, here))
        if identifier is None:
            label = f'<a class="label" href="{href}"{attribute}><span class="mark">[+]</span> {html.escape(caption)}</a>'
        else:
            label = (f'<button type="button" class="toggle" aria-expanded="true" data-group="{identifier}">'
                     f'<span class="mark">[-]</span></button>'
                     f'<a class="label" href="{href}"{attribute}>{html.escape(caption)}</a>')
        rows.append(f'<li class="{classes}"{member}><span class="lines" aria-hidden="true">{html.escape(prefix)}</span>'
                    f'{label}</li>')

    def walk(directory: PurePosixPath, prefix: str, above: list[str]) -> None:
        nonlocal member
        items = kids.get(directory, [])
        for k, (path, page) in enumerate(items):
            last = k == len(items) - 1
            member = f' data-in="{" ".join(above)}"' if above else ""
            if page.name.name != "README.md":
                row(prefix + ("└─" if last else "├─"), path.name, page, "page")
                continue
            opened = current.name.is_relative_to(path)
            identifier = f"reference-{len(rows)}" if opened else None
            package_row(prefix + ("└─" if last else "├─"), path.name, page, identifier)
            if identifier:
                walk(path, prefix + ("  " if last else "│ "), [*above, identifier])
        member = ""

    row("└─", language.library_reference, pages["reference/README.md"], "page")
    walk(PurePosixPath("reference"), "  ", [])
    return "\n".join(rows)


_MIRRORED = str.maketrans("├└┌", "┤┘┐")

_SECTION = re.compile(r'<h2 id="([^"]+)">(.*?)<a class="anchor"', re.S)


def page_sections(page: Page) -> list[tuple[str, str]]:
    """The ``##`` sections of a rendered page: (anchor, caption)."""
    return [(html.unescape(anchor), html.unescape(re.sub(r"<[^>]+>", "", caption)))
            for anchor, caption in _SECTION.findall(page.body)]


def write_page(out: Path, page: Page, *, language: Language, tree: str, previous: Page | None,
               following: Page | None, alternates: dict[str, PurePosixPath], base_url: str | None,
               menu: dict[str, PurePosixPath] | None = None, font: str = "system",
               palette: str = "palette.css") -> None:
    """*alternates* are the same page in other languages (hreflang); *menu*,
    what the Language menu offers, is those or else each language's contents;
    *palette* is the stylesheet under ``assets/`` that colours the page (a theme's
    page wears that theme's)."""
    here = page.out

    def link(target: PurePosixPath | str) -> str:
        return html.escape(relative(target, here))

    contents = PurePosixPath(language.directory) / "index.html"
    head = []
    if base_url:
        canonical = base_url + str(here).removesuffix("index.html")
        head.append(f'<link rel="canonical" href="{html.escape(canonical)}">')
    for code, target in alternates.items():
        url = (base_url + str(target).removesuffix("index.html")) if base_url else relative(target, here)
        head.append(f'<link rel="alternate" hreflang="{BY_CODE[code].tag}" href="{html.escape(url)}">')
    languages = "\n".join(
        f'<li><a href="{link(target)}" lang="{BY_CODE[code].tag}"'
        f'{" aria-current=\"true\"" if code == language.code else ""}>{html.escape(BY_CODE[code].name)}</a></li>'
        for code, target in (menu or alternates).items()
    )
    note = ""
    if page.fallback:
        note = f'<p class="note" lang="{language.tag}">{html.escape(language.untranslated)}</p>\n'
    elif page.outdated:
        note = f'<p class="note" lang="{language.tag}">{html.escape(language.outdated)}</p>\n'
    keys = [("1", language.help, link(contents), "contents")]
    keys.append(("2", language.install, link("install/index.html"), "install"))
    if previous is not None:
        keys.append(("3", language.previous, link(previous.out), "previous"))
    if following is not None:
        keys.append(("4", language.next, link(following.out), "next"))
    source_path = page.source.resolve().relative_to(ROOT).as_posix()  # the Markdown shown, English when standing in
    keys.append(("8", language.source, html.escape(f"{GITHUB}/blob/master/{source_path}"), "source"))
    keybar = "\n".join(
        f'<a href="{href}" data-key="F{number}" rel="{rel}"><span class="key">{number}</span>{html.escape(caption)}</a>'
        if rel in ("previous", "next") else
        f'<a href="{href}" data-key="F{number}" rel="noopener"><span class="key">{number}</span>'
        f'{html.escape(caption)}</a>'
        if rel == "source" else
        f'<a href="{href}" data-key="F{number}"><span class="key">{number}</span>{html.escape(caption)}</a>'
        for number, caption, href, rel in keys
    )
    text_language = ENGLISH if page.fallback or page.site else language
    rendered = TEMPLATE.substitute(
        lang=language.tag,
        dir="rtl" if language.rtl else "ltr",
        text_lang=text_language.tag,
        text_dir="rtl" if text_language.rtl else "ltr",
        font_class=font,
        menu_font=hot(language.font),
        font_system=html.escape(language.font_system),
        font_vga=html.escape(language.font_vga),
        title=html.escape(page.title),
        page_title=html.escape(page.title if page.title == "Navigator" else f"{page.title} - Navigator"),
        description=html.escape(description_of(page)),
        assets=link("assets/") ,
        palette=palette,
        head="\n".join(head),
        home=link("index.html"),
        menu_contents=hot(language.contents),
        contents=link(contents),
        menu_install=hot(language.install),
        install=link("install/index.html"),
        menu_themes=hot(language.themes),
        themes=link(theme_pages.gallery_out(language.code)),
        menu_guides=hot(language.guides),
        guides=link(DEV / "guides" / (language.directory if (DEVDOCS / "guides").is_dir() else "en") / "index.html"),
        menu_reference=hot(language.reference),
        reference=link(DEV / "reference" / "index.html"),
        github=GITHUB,
        menu_language=hot(language.language),
        languages=languages,
        tree_title=html.escape(language.contents),
        tree=tree,
        note=note,
        body=page.body,
        keybar=keybar,
    )
    target = out / here
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(rendered, encoding="utf-8")
    # Only the page's own write reads its body (its sections, its description): kept for all
    # eleven thousand pages it took over 2 GB, more than a small server has.
    page.body = ""


def description_of(page: Page) -> str:
    """The page's first paragraph as plain text, for search engines' snippets."""
    found = re.search(r"<p>(.*?)</p>", page.body, re.S)
    text = re.sub(r"<[^>]+>", "", found.group(1)) if found else page.title
    text = " ".join(html.unescape(text).split())
    return text if len(text) <= 200 else text[:197].rsplit(" ", 1)[0] + "..."


# -- the site --------------------------------------------------------------------------------------------------

def prepare(out: Path) -> None:
    """Empty *out* for a build, refusing a directory no build made."""
    if out.exists() and any(out.iterdir()):
        if not (out / MARKER).is_file():
            sys.exit(f"{out} is not empty and no build made it (no {MARKER}); refusing to empty it")
        shutil.rmtree(out)
    out.mkdir(parents=True, exist_ok=True)
    (out / MARKER).write_text("Written by tools/website/build.py; the whole directory is replaced by the next build.\n")


def build(out: Path, languages: list[Language], base_url: str | None, font: str = "system",
          themes: list[str] | None = None, shot_cache: Path | None = None, repaint: bool = False,
          jobs: int | None = None) -> list[Page]:
    """Build the site into *out*: Help in each of *languages*, the site's own pages, the theme
    gallery and a page for each of *themes* (every shipped one by default, none for an empty
    list), the developer documentation when there is any, the assets and, with *base_url*,
    ``sitemap.xml``; returns the pages written.  The themes' pictures are kept in *shot_cache*
    between builds, painted again only when stale or with *repaint*, *jobs* at once
    (``theme_pages.paint_all``)."""
    if base_url and not base_url.endswith("/"):
        base_url += "/"
    prepare(out)
    assets: set[tuple[Path, PurePosixPath]] = set()
    written: list[Page] = []

    # Help, in each language, rendered a language at a time and each page's body dropped once it
    # is written (write_page), so the whole site is never in memory at once.
    by_language: dict[str, list[Page]] = {}
    codes = [language.code for language in languages]
    for language in languages:
        pages_ = help_pages(language)
        for page in pages_:
            render(page, assets)
        ordered = by_language[language.code] = order_of(language, pages_)
        pages = {str(page.name): page for page in ordered}
        for i, page in enumerate(ordered):
            alternates = {code: PurePosixPath(BY_CODE[code].directory) / page.out.relative_to(language.directory)
                          for code in codes}
            write_page(out, page, language=language, tree=tree_html(language, page, pages),
                       previous=ordered[i - 1] if i else None,
                       following=ordered[i + 1] if i + 1 < len(ordered) else None,
                       alternates=alternates, base_url=base_url, font=font)
            written.append(page)

    english_tree_pages = {str(page.name): page for page in by_language.get("en", [])}
    # The site's own pages, in English: the front page and Install.
    first = languages[0]
    tree_pages = english_tree_pages or {str(page.name): page for page in by_language[first.code]}
    for name, where in (("index.md", PurePosixPath("index.html")), ("install.md", PurePosixPath("install/index.html"))):
        page = Page(ENGLISH, PurePosixPath(name), HERE / "pages" / name, where, site=True)
        render(page, assets, languages)
        tree = tree_html(ENGLISH if "en" in by_language else first, None, tree_pages, where)
        root_alternates = {code: PurePosixPath(BY_CODE[code].directory) / "index.html" for code in by_language}
        write_page(out, page, language=ENGLISH, tree=tree, previous=None, following=None,
                   alternates=root_alternates if name == "index.md" else {}, base_url=base_url,
                   menu=root_alternates, font=font)
        written.append(page)

    # The themes, in each language: the gallery and a page each, painted now (theme_pages).
    shown = theme_pages.shipped_themes(themes)
    if shown:
        written.extend(build_themes(out, languages, by_language, shown, base_url, font, shot_cache, repaint,
                                    jobs))

    # The developer documentation: the guides in each language, the rest in English.
    if DEVDOCS.is_dir():
        shared = dev_pages()
        guides = {language.code: guide_pages(language) for language in languages}
        showroom = {language.code: widget_pages(language) for language in languages}
        for page in shared:  # every language's tree names them
            render(page, assets)
        pages = {str(page.name): page for page in shared}
        kids = dev_children({name: page for name, page in pages.items() if name.startswith("reference/")})
        menu = {code: PurePosixPath(BY_CODE[code].directory) / "index.html" for code in by_language}
        for language in languages:
            ordered, widgets = guides[language.code], showroom[language.code]
            for page in [*ordered, *widgets]:  # a language at a time, as Help's
                render(page, assets)
            for run, every in ((ordered, guides), (widgets, showroom)):
                for i, page in enumerate(run):
                    alternates = {code: every[code][i].out for code in every}
                    write_page(out, page, language=language,
                               tree=dev_tree_html(page, pages, ordered, kids, widgets),
                               previous=run[i - 1] if i else None,
                               following=run[i + 1] if i + 1 < len(run) else None,
                               alternates=alternates, base_url=base_url, font=font)
                    written.append(page)
        english_guides = guides.get("en") or next(iter(guides.values()))
        widgets = showroom.get("en") or next(iter(showroom.values()))
        for i, page in enumerate(shared):
            section = page.name.parts[0] if len(page.name.parts) > 1 else ""
            previous = shared[i - 1] if i and (shared[i - 1].name.parts[0] == section) else None
            following = (shared[i + 1] if i + 1 < len(shared) and shared[i + 1].name.parts[0] == section
                         else None)
            write_page(out, page, language=ENGLISH, tree=dev_tree_html(page, pages, english_guides, kids, widgets),
                       previous=previous, following=following, alternates={}, base_url=base_url, menu=menu,
                       font=font)
            written.append(page)

    # What the pages show, and what every page loads.
    for disk, target in sorted(assets):
        if not disk.is_file():
            raise FileNotFoundError(f"{disk} is linked but missing")
        (out / target).parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(disk, out / target)
    static = out / "assets"
    static.mkdir(exist_ok=True)
    for name in ("site.css", "site.js", *FAVICONS):
        shutil.copyfile(HERE / "static" / name, static / name)
    # Also where a browser, a feed reader or a crawler looks without being told.
    shutil.copyfile(HERE / "static" / "favicon.ico", out / "favicon.ico")
    (static / "fonts").mkdir(exist_ok=True)  # always: the Font menu can choose it on any page
    for name in (VGA_FONT, "LICENSE.TXT"):
        shutil.copyfile(HERE / "static" / "fonts" / name, static / "fonts" / name)
    (static / "palette.css").write_text(palette_css(), encoding="utf-8")

    write_not_found(out, base_url)
    if base_url:
        urls = "\n".join(f"  <url><loc>{html.escape(base_url + str(page.out).removesuffix('index.html'))}</loc></url>"
                         for page in written)
        (out / "sitemap.xml").write_text(
            '<?xml version="1.0" encoding="UTF-8"?>\n'
            '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + urls + "\n</urlset>\n",
            encoding="utf-8")
        (out / "robots.txt").write_text(f"User-agent: *\nAllow: /\nSitemap: {base_url}sitemap.xml\n", encoding="utf-8")

    clash = {path.name for path in out.iterdir()} & RESERVED
    if clash:
        sys.exit(f"the site wrote {sorted(clash)}, which gh-pages keeps for the package repositories")
    return written


def build_themes(out: Path, languages: list[Language], by_language: dict[str, list[Page]],
                 themes: list[theme_pages.Theme], base_url: str | None, font: str,
                 shot_cache: Path | None = None, repaint: bool = False, jobs: int | None = None) -> list[Page]:
    """The theme gallery and a page a theme in each of *languages*, each theme's page in its own
    colours (``assets/palette-NAME.css``); every picture is painted in its theme and language into
    a temporary directory and written into the pages."""
    codes = [language.code for language in languages]
    written: list[Page] = []

    def progress(done: int, total: int) -> None:
        if done == total or done % 500 == 0:
            print(f"themes: {done}/{total} screens painted", file=sys.stderr, flush=True)

    (out / "assets").mkdir(parents=True, exist_ok=True)
    for theme in themes:
        (out / "assets" / f"palette-{theme.name}.css").write_text(palette_css(theme.sheet), encoding="utf-8")
    # Beside the site, not in /tmp: some 550 MB of pictures without a cache, and /tmp is often
    # a small tmpfs (a server's 478 MB ran out at screen 10,000).
    with tempfile.TemporaryDirectory(dir=out.parent, prefix=".theme-shots-") as scratch:
        shots = theme_pages.paint_all(themes, codes, Path(scratch), progress=progress, cache=shot_cache,
                                      repaint=repaint, jobs=jobs)
        for language in languages:
            code = language.code
            help_pages_ = {str(page.name): page for page in by_language[code]}
            colours = help_pages_["customizing.md"]
            gallery = Page(language, PurePosixPath("themes/index"), Path(theme_pages.__file__),
                           theme_pages.gallery_out(code), theme=True, title=language.themes,
                           body=theme_pages.gallery_body(code, themes, shots, inline_svg,
                                                         (colours.out, colours.title)))
            pages = [Page(language, PurePosixPath(f"themes/{theme.name}"), theme.sheet,
                          theme_pages.theme_out(code, theme.name), theme=True,
                          title=theme_pages.theme_title(code, theme),
                          body=theme_pages.theme_body(code, theme, shots, inline_svg, language.themes))
                     for theme in themes]

            def tree(page: Page) -> str:
                return tree_html(language, None, help_pages_, page.out)

            write_page(out, gallery, language=language, tree=tree(gallery), previous=None,
                       following=pages[0] if pages else None,
                       alternates={other: theme_pages.gallery_out(other) for other in codes},
                       base_url=base_url, font=font)
            written.append(gallery)
            for i, (theme, page) in enumerate(zip(themes, pages)):
                write_page(out, page, language=language, tree=tree(page), previous=pages[i - 1] if i else gallery,
                           following=pages[i + 1] if i + 1 < len(pages) else None,
                           alternates={other: theme_pages.theme_out(other, theme.name) for other in codes},
                           base_url=base_url, font=font, palette=f"palette-{theme.name}.css")
                written.append(page)
    return written


def write_not_found(out: Path, base_url: str | None) -> None:
    """``404.html``: served at whatever address was missing, so its links
    cannot be relative -- they are the canonical site's, or the root's."""
    root = base_url or "/"
    (out / "404.html").write_text(f"""<!doctype html>
<html lang="en">
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Not found - Navigator</title>
<link rel="icon" href="{root}assets/favicon.ico" sizes="16x16 32x32 48x48">
<link rel="icon" href="{root}assets/favicon.svg" type="image/svg+xml">
<link rel="stylesheet" href="{root}assets/palette.css">
<link rel="stylesheet" href="{root}assets/site.css">
<body class="not-found">
<main class="window dialog">
<div class="frame"><h1 class="caption">Error</h1>
<p>There is no such page.</p>
<p class="buttons"><a class="button" href="{root}"><span class="hot">O</span>K</a></p>
</div>
</main>
</body>
</html>
""", encoding="utf-8")


# -- checking --------------------------------------------------------------------------------------------------

class _Links(HTMLParser):
    def __init__(self) -> None:
        super().__init__()
        self.ids: set[str] = set()
        self.refs: list[tuple[str, str]] = []
        self.images_without_alt: list[str] = []

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        values = dict(attrs)
        if values.get("id"):
            self.ids.add(values["id"] or "")
        for name in ("href", "src"):
            if values.get(name):
                self.refs.append((tag, values[name] or ""))
        if tag == "img" and not (values.get("alt") or "").strip():
            self.images_without_alt.append(values.get("src") or "")


def check(out: Path, pages: list[Page]) -> list[str]:
    """What is wrong with the site built in *out*: links and anchors that lead
    nowhere, pictures without alt text, and headings whose anchor is not the
    one Help gives them."""
    problems: list[str] = []
    parsed: dict[Path, _Links] = {}
    for file in out.rglob("*.html"):
        links = _Links()
        links.feed(file.read_text(encoding="utf-8"))
        parsed[file] = links
    # Built with --no-themes, every menu still links the gallery, which the published site has.
    themeless = not any(out.glob("*/themes/index.html"))
    for file, links in parsed.items():
        if file.name == "404.html":
            continue
        where = file.relative_to(out)
        for src in links.images_without_alt:
            problems.append(f"{where}: picture {src} has no alt text")
        for tag, ref in links.refs:
            if _SCHEME.match(ref) or ref.startswith("//"):
                continue
            path, _, anchor = ref.partition("#")
            target = (file.parent / unquote(path)).resolve() if path else file
            if path.endswith("/") or target.is_dir():
                target = target / "index.html"
            if not target.is_file():
                if themeless and target.parent.name == "themes" and target.parent.parent.parent == out.resolve():
                    continue
                problems.append(f"{where}: {tag} {ref} leads nowhere")
                continue
            if anchor and target.suffix == ".html":
                ids = parsed[target].ids if target in parsed else set()
                if unquote(anchor) not in ids:
                    problems.append(f"{where}: no #{unquote(anchor)} in {target.relative_to(out)}")
    for page in pages:
        if page.site or page.dev or page.theme:
            continue
        helps = set(help_markdown.render(page.source.read_bytes(), 80).anchors)
        if set(page.anchors) != helps:
            problems.append(f"{page.out}: anchors {sorted(set(page.anchors) ^ helps)} differ from Help's")
    if not (out / "assets" / "fonts" / VGA_FONT).is_file():
        problems.append(f"assets/fonts/{VGA_FONT} is missing")
    return problems


def main(argv: list[str] | None = None) -> int:
    """Build the site into ``--out``, or with ``--check`` into a temporary directory, returning 1 on
    a broken link or anchor."""
    parser_ = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser_.add_argument("--out", type=Path, default=DEFAULT_OUT, help="where to write the site (build/site)")
    parser_.add_argument("--base-url", help="the canonical address the site is served at, such as "
                                            "https://navigatorfm.org/ (canonical links and sitemap.xml)")
    parser_.add_argument("--language", action="append", choices=[language.code for language in LANGUAGES],
                         help="build only this language (repeatable); every language by default")
    parser_.add_argument("--font", choices=FONTS, default="system",
                         help="the font a first visit shows (system by default); the Font menu switches, and remembers")
    parser_.add_argument("--theme", action="append", dest="themes", metavar="NAME",
                         choices=[theme.name for theme in theme_pages.shipped_themes()],
                         help="give only this theme a page (repeatable); every shipped theme by default")
    parser_.add_argument("--no-themes", action="store_true", help="leave the theme gallery and pages out")
    parser_.add_argument("--shot-cache", type=Path, default=DEFAULT_SHOT_CACHE, metavar="DIR",
                         help="where the themes' pictures are kept between builds (%(default)s)")
    parser_.add_argument("--no-shot-cache", action="store_true",
                         help="paint every theme picture into a temporary directory and keep none")
    parser_.add_argument("--repaint", action="store_true",
                         help="paint every theme picture again, even those the cache holds")
    parser_.add_argument("--jobs", type=int, metavar="N",
                         help="theme pictures painted at once (default: one a processor, as many as the free "
                              "memory holds)")
    parser_.add_argument("--check", action="store_true",
                         help="build into a temporary directory and exit 1 on a broken link or anchor")
    parser_.add_argument("--own-names", action="store_true",
                         help="print the names the site writes at the top of its tree, one a line, and build nothing")
    args = parser_.parse_args(argv)
    if args.own_names:
        print("\n".join(OWN_NAMES))
        return 0
    languages = [BY_CODE[code] for code in args.language] if args.language else LANGUAGES
    if "en" not in [language.code for language in languages]:
        languages = [ENGLISH, *languages]  # the site's own pages and every fallback are English
    themes = [] if args.no_themes else args.themes
    cache = None if args.no_shot_cache else args.shot_cache
    if args.check:
        # Under build/, not /tmp: the whole site is over a GB, and /tmp is often a small tmpfs.
        DEFAULT_OUT.parent.mkdir(parents=True, exist_ok=True)
        with tempfile.TemporaryDirectory(dir=DEFAULT_OUT.parent, prefix="site-check-") as scratch:
            out = Path(scratch) / "site"
            pages = build(out, languages, args.base_url, args.font, themes, cache, args.repaint, args.jobs)
            problems = check(out, pages)
        for problem in problems:
            print(problem, file=sys.stderr)
        print(f"{len(pages)} pages, {len(problems)} problems")
        return 1 if problems else 0
    pages = build(args.out, languages, args.base_url, args.font, themes, cache, args.repaint, args.jobs)
    print(f"{len(pages)} pages written to {args.out}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
