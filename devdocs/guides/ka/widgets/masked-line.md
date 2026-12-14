<!-- source: 10fdcd9cbfc8 -->
# MaskedLine

ხაზი, რომლის ციფრებსაც ფიქსირებული ადგილები აქვს: თარიღი, დრო, ფაილის რეჟიმი. გამყოფები ხაზის ნაწილია და მათ
ზემოდან ვერაფერს აკრეფთ; შედის მხოლოდ ციფრი და მხოლოდ ციფრისთვის განკუთვნილ ადგილზე. ქვეშ [InputLine](input-line.md)
დევს, ასე რომ ის იქ დგება, სადაც შეყვანის ხაზი დადგებოდა.

![ორი ნიღბიანი ხაზი დიალოგში: თარიღი და ფაილის რვაობითი რეჟიმი](../../en/widgets/shots/masked-line.svg)

## მარკირებაში

```nml
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.label import Label
from navml.widgets.dialog.masked_line import MaskedLine

#: Set a file's date and mode.
StampDialog(Dialog):
    modal_width: 36
    modal_height: 11
    title: "Stamp"

    Label:
        x: 2
        y: 2
        width: 8
        text: "~D~ate"
        link: date

    MaskedLine:
        id: date
        x: 11
        y: 2
        width: 12
        mask: "99-99-9999"

    Label:
        x: 2
        y: 4
        width: 8
        text: "~M~ode"
        link: mode

    MaskedLine:
        id: mode
        x: 11
        y: 4
        width: 6
        mask: "9999"
        base: 8
```

`mask` ფორმაა: `9` ციფრის ადგილია, `A` — 12-საათიანი დროის `am`/`pm`-ის `a`-ს ან `p`-ს ადგილი, დანარჩენი ყველაფერი
კი ისე იხატება, როგორიც არის, და მასზე კურსორი გადახტება. `mask_for("%d-%m-%Y")` (იმავე მოდულში) ნიღაბს `strftime`-ის
ფორმატიდან აწარმოებს.

## Python-ში

<!-- shot: 42x13 -->
```python
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.label import Label
from navml.widgets.dialog.masked_line import MaskedLine


def example() -> Dialog:
    dialog = Dialog(title="Stamp", modal_width=36, modal_height=11)
    date = MaskedLine(parent=dialog, x=11, y=2, width=12, mask="99-99-9999", value="31-12-1999")
    mode = MaskedLine(parent=dialog, x=11, y=4, width=6, mask="9999", base=8, value="0644")
    Label(parent=dialog, x=2, y=2, width=8, text="~D~ate", link=date)
    Label(parent=dialog, x=2, y=4, width=8, text="~M~ode", link=mode)
    return dialog
```

`value` მთელი ტექსტია, გამყოფების ჩათვლით. ცარიელი ხაზი ცარიელი რჩება, სანამ ციფრი არ შევა; ამის შემდეგ ცარიელი
ადგილი ჰარია, ამიტომ `value` შეამოწმეთ, სანამ მას თარიღად წაიკითხავთ.

## თვისებები

| თვისება | ნაგულისხმევი | რა არის |
|---|---|---|
| `mask` | `""` | ფორმა: `9` ციფრის ადგილი, `A` `am`/`pm`-ის ადგილი, დანარჩენი ყველაფერი — ლიტერალი. |
| `base` | `10` | რომელ ციფრებს იღებს ადგილი, `0`-დან `base - 1`-მდე; ფაილის რეჟიმისთვის რვა. |
| `page_keys` | `True` | ცვლის თუ არა PgUp და PgDn ადგილს ათით; გამორთულისას ისინი გარეთ გადაეცემა. |
| `value` | `""` | ტექსტი, როგორც [InputLine](input-line.md)-ისა. |

## ღილაკები

| ღილაკი | რას აკეთებს |
|---|---|
| ციფრი | გადაწერს ტექსტის კურსორის (caret) ქვეშ მყოფ ადგილს; ტექსტის კურსორი შემდეგზე გადადის |
| `a`, `p` | აყენებს `am`/`pm`-ის ადგილს, სადაც არ უნდა იყოს ტექსტის კურსორი |
| Left, Right, Home, End | ადგილებს შორის გადაადგილება |
| Up, Down | ტექსტის კურსორის ქვეშ მყოფი რიცხვის შეცვლა ადგილის მნიშვნელობით, გადატანითა და წრიულად |
| PgUp, PgDn | შეცვლა ამის ათმაგით |
| Delete, Backspace | ტექსტის კურსორის ქვეშ მყოფი ადგილის გასუფთავება; Backspace ამის შემდეგ უკან იწევს |
| Alt+Down | ჩამოშლის თავისი ღილაკის ამრჩევს [DateField](date-field.md)-ში ან [TimeField](time-field.md)-ში |

ყველა სხვა ღილაკი უარყოფილია, ასოებისა და ჩასმის ჩათვლით, გარდა დიალოგის საკუთარისა.

## იხილეთ აგრეთვე

- [`MaskedLine` ბიბლიოთეკის ცნობარში](../../../reference/navml/widgets/dialog/masked_line/masked_line.md#maskedline)
- [MaskedField](masked-field.md), [DateField](date-field.md), [TimeField](time-field.md), [InputLine](input-line.md)
- [დიალოგები და მართვის ელემენტები](../09-dialogs-and-controls.md)
