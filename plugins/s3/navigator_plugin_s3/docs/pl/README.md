# Amazon S3

Wtyczka S3 otwiera buckety w panelu: w Amazon S3 albo w dowolnej usłudze, która mówi jego protokołem, takiej jak MinIO, Ceph, Cloudflare R2, Backblaze B2, Wasabi czy DigitalOcean Spaces. Możesz je przeglądać, wyświetlać i edytować pliki oraz kopiować pliki do środka i na zewnątrz klawiszem `F5`. Wymaga pakietu Pythona `boto3`, który instaluje się razem z wtyczką.

## Otwieranie bucketu

`Narzędzia > Połączenie > S3 (Amazon S3)...` (lub *S3* w sekcji *Połączenie* listy `Alt+F1`/`Alt+F2`) otwiera menedżer połączeń taki jak dla innych protokołów (strona pomocy *Połączenia*), z tymi wierszami:

| Wiersz | Co to jest |
|---|---|
| *Endpoint* | Adres usługi. Nowe połączenie zaczyna się od adresu Amazona, `s3.amazonaws.com`; działa też adres regionalny, taki jak `s3.eu-west-1.amazonaws.com`. Każdy inny adres, taki jak `minio.lan:9000`, to osobna usługa |
| *Klucz dostępu* | Kim jesteś. Puste pole oznacza już skonfigurowane poświadczenia AWS (środowisko, `~/.aws`, rola instancji); nazwa profilu z `~/.aws` oznacza ten profil; wszystko inne jest identyfikatorem klucza dostępu, a o jego klucz tajny program pyta jak o hasło |
| *Bucket/katalog* | Bucket i katalog w nim, w którym zaczyna panel. Puste pole wyświetla listę bucketów |
| *Szyfruj TLS (HTTPS)* | Gdy jest zaznaczone, usługa jest osiągana przez HTTPS (`s3://`); gdy nie jest, przez zwykłe HTTP (`s3+http://`), jak często bywa z MinIO na sąsiedniej maszynie |

Klucz tajny można przechować w pęku kluczy pulpitu, gdy program o niego pyta; nigdy nie jest zapisywany nigdzie indziej.

Z wiersza poleceń: `nav s3://s3.amazonaws.com/bucket/dir` lub `nav s3+http://KEY@minio.lan:9000/bucket`.

## Co jest wyświetlane

Korzeń wymienia buckety konta. Klucz, który nie może ich wymienić, nadal może otworzyć bucket po nazwie. Wewnątrz bucketu katalogami są prefiksy obiektów aż do `/`.

- Plik kopiowany do środka jest wysyłany w całości: duży plik idzie w częściach w miarę odczytywania.
- Zmiana nazwy pliku kopiuje go na serwerze i usuwa oryginał. Katalog jest kopiowany, a potem usuwany.
- Obiekty nie mają uprawnień, właścicieli ani dowiązań do ustawienia, a ich czas to chwila wysłania.

## Gdy coś zawodzi

Endpoint, z którym nie można się połączyć, zamyka połączenie, a panel wraca na dysk. O błędny klucz tajny program pyta ponownie. Bez żadnych poświadczeń Navigator prosi o podanie klucza dostępu lub skonfigurowanie go w `~/.aws`.
