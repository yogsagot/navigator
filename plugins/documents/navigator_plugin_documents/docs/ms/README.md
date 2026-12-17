# Dokumen

Pemalam documents membolehkan F3 membaca buku, dokumen pejabat, buku nota, reStructuredText dan PDF. Semuanya dibuka
dalam *Paparan markup* pemapar, disusun seperti halaman HTML: tajuk, perenggan, senarai, jadual yang dilukis dengan
aksara kotak, dan pautan yang boleh anda ikuti. `Shift+F3`, atau `Lihat > Paparan markup`, kembali kepada bait fail itu
sendiri.

| Fail | Apa yang dipaparkan |
|---|---|
| `.epub` | Buku EPUB: tajuknya, kemudian setiap bab mengikut urutan bacaan |
| `.docx`, `.docm`, `.dotx`, `.dotm` | Dokumen Word: tajuk, senarai bernombor dan berbutir, jadual, huruf tebal dan condong, pautan, kemudian nota kaki dan nota akhir |
| `.odt`, `.ott` | Teks OpenDocument: tajuk, senarai, jadual, pautan, kemudian nota |
| `.ods`, `.ots` | Hamparan OpenDocument: setiap helaian satu tajuk dan jadual tentang apa yang dipaparkan oleh selnya, paling banyak 2000 baris dan 256 lajur |
| `.odp`, `.otp` | Persembahan OpenDocument: setiap slaid satu tajuk dan teksnya |
| `.fb2`, `.fb2.zip` | Buku FictionBook: tajuk, pengarang, anotasi, kemudian bab, puisi dan epigrafnya |
| `.ipynb` | Buku nota Jupyter: sel Markdown-nya, setiap sel kod diwarnakan dalam bahasa kernel, dan apa yang dicetak oleh sel itu |
| `.rst`, `.rest` | Halaman reStructuredText: bahagian, senarai, jadual, blok literal dan pautan, dibaca oleh docutils |
| `.pdf` | Teks PDF, halaman demi halaman, dibaca oleh pypdf. Gambar ditinggalkan, dan `F7` tidak menemui teks PDF, yang dimampatkan di dalam fail |

Apa yang disusun oleh pemproses kata (fon, pemisah halaman, gambar, lajur) tidak dipaparkan; gambar ialah
keterangannya dalam kurungan, jika ada. Fail sehingga 64 MiB dibuka; hanya teksnya dibaca.

Fail yang bukan seperti yang dikatakan namanya, atau rosak, dibuka sebagai halaman yang menyatakan sebabnya. Begitu juga
dokumen yang disulitkan, atau dokumen yang bahagiannya akan dinyahpek menjadi jauh lebih besar daripada isi fail itu.

## Tetapan

*Pilihan > Tetapan > Dokumen* menentukan sama ada F3 memaparkan reStructuredText dan PDF, dan nama fail yang diambil oleh
setiap satu, sebagai topeng yang dipisahkan dengan `;`. Format yang dimatikan dibuka sebagai teks fail itu sendiri.
Perubahan berkuat kuasa mulai fail seterusnya yang dibuka oleh F3.
