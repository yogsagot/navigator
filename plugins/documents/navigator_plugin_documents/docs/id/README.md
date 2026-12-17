# Dokumen

Plugin documents memungkinkan F3 membaca buku, dokumen perkantoran, notebook, reStructuredText, dan PDF. Semuanya
terbuka di *Tampilan markup* penampil, ditata seperti halaman HTML: judul, paragraf, daftar, tabel yang digambar
dengan karakter kotak, dan tautan yang dapat diikuti. `Shift+F3`, atau `Lihat > Tampilan markup`, kembali ke byte
berkas itu sendiri.

| Berkas | Yang ditampilkan |
|---|---|
| `.epub` | Buku EPUB: judulnya, lalu setiap bab sesuai urutan baca |
| `.docx`, `.docm`, `.dotx`, `.dotm` | Dokumen Word: judul, daftar bernomor dan berbutir, tabel, tebal dan miring, tautan, lalu catatan kaki dan catatan akhir |
| `.odt`, `.ott` | Teks OpenDocument: judul, daftar, tabel, tautan, lalu catatannya |
| `.ods`, `.ots` | Lembar kerja OpenDocument: setiap lembar menjadi judul dan tabel berisi apa yang ditampilkan selnya, paling banyak 2000 baris dan 256 kolom |
| `.odp`, `.otp` | Presentasi OpenDocument: setiap slide menjadi judul dan teksnya |
| `.fb2`, `.fb2.zip` | Buku FictionBook: judul, penulis, anotasi, lalu bab, puisi, dan epigrafnya |
| `.ipynb` | Notebook Jupyter: sel Markdown-nya, setiap sel kode diwarnai menurut bahasa kernel, dan apa yang dicetak sel tersebut |
| `.rst`, `.rest` | Halaman reStructuredText: bagian, daftar, tabel, blok literal, dan tautan, dibaca oleh docutils |
| `.pdf` | Teks PDF, halaman demi halaman, dibaca oleh pypdf. Gambar dilewati, dan `F7` tidak menemukan teks PDF, yang dikemas di dalam berkas |

Apa yang ditata oleh pengolah kata -- fon, pemisah halaman, gambar, kolom -- tidak ditampilkan; gambar menjadi
deskripsinya dalam kurung siku, bila ada. Berkas hingga 64 MiB dapat dibuka; hanya teksnya yang dibaca.

Berkas yang bukan seperti yang dikatakan namanya, atau rusak, terbuka sebagai halaman yang menjelaskan alasannya.
Begitu pula dokumen yang terenkripsi, atau dokumen yang bagian-bagiannya akan terurai jauh lebih besar daripada isi
berkasnya.

## Pengaturan

*Opsi > Pengaturan > Dokumen* menentukan apakah F3 menampilkan reStructuredText dan PDF sebagai halaman, dan nama
berkas mana yang diambil masing-masing, sebagai masker yang dipisahkan dengan `;`. Format yang dimatikan terbuka
sebagai teks berkas itu sendiri. Perubahan berlaku mulai berkas berikutnya yang dibuka F3.
