# Kubernetes

Kubernetes eklentisi, pod'larınızın kapsayıcılarının içindeki dosyaları, Navigator'ın bir Docker kapsayıcısınınkileri
açtığı gibi bir panelde açar: onlara göz atın, görüntüleyin ve düzenleyin, `F5` ile dosyaları içeri ve dışarı
kopyalayın. Bir kapsayıcıda kabuk da açar. Her adım için `kubectl` çalıştırır; bu yüzden `kubectl` kurulu ve
kümeniz için yapılandırılmış olmalıdır (`kubectl get pods` çalışmalıdır).

## Bir pod'u açmak

`Araçlar > Bağlantı > Kubernetes pod'u...` (ya da `Alt+F1`/`Alt+F2` kutusunda *Bağlantı* altındaki *Kubernetes
pod'u...*) bir bağlantı yöneticisi açar. Kayıtlı bağlantılarınızın altında, geçerli context'in pod'larında çalışan
her kapsayıcıyı `namespace/pod/container` biçiminde listeler; birini seçin ve *Bağlan* düğmesine basın. `Ctrl+R`
listeyi yeniden okur. *Yeni* seçileni kayıtlı bir bağlantı olarak saklar.

Komut satırından: `nav k8s://CONTEXT/NAMESPACE/POD/CONTAINER/path` ya da geçerli context'in `default` namespace'i
için `nav k8s:///default/`.

## Neler gösterilir

İlk üç düzey kümeye aittir:

| Nerede | Neler listelenir |
|---|---|
| Kök | Context'in namespace'leri |
| Bir namespace | Pod'ları, her biri ne zaman başladığıyla. Çalışmayan bir pod da listelenir ve içine girildiğinde nedeni söylenir |
| Bir pod | Kapsayıcıları |
| Bir kapsayıcı | Dosyaları, `/` dizininden başlayarak |

Bir kapsayıcının içinde her şey bir Docker kapsayıcısındaki gibi çalışır: görüntüleme, düzenleme, içeri ve dışarı
kopyalama, dizin oluşturma, yeniden adlandırma, silme, öznitelikler, bağlantılar. Namespace'lerin, pod'ların ve
kapsayıcıların kendileri buradan değiştirilemez ve bir dosya bir kapsayıcıdan diğerine tek adımda taşınamaz (onun
yerine kopyalanır ve özgün dosya silinir).

Bir kapsayıcının dosyalarının okunabilmesi için onda bir kabuk (`sh`) ve olağan araçlar (`ls`, `stat`, `cat`)
bulunmalıdır. Distroless bir kapsayıcıda (yalnızca uygulamayı içeren, dağıtımsız bir imaj) bunların hiçbiri yoktur
ve Navigator bunu söyler.

## Bir kapsayıcıda kabuk

`Araçlar > Uzak kabuk > Kubernetes pod'u...` aynı bağlantı yöneticisinde bir kapsayıcı seçer ve orada, seçilen
dizinde bir kabuk açar (`kubectl exec -it`); kapsayıcıda varsa `bash` kullanılır. Kabuktan çıktığınızda pencere
kapanır; `kubectl`'in kendisi başarısız olduysa nedenini okuyabilmeniz için açık kalır.

## Context'ler

Context, adresin ana makinesidir: `k8s://prod/...` `kubectl`'in `prod` context'ini kullanır, boş olan
(`k8s:///...`) ise geçerli context'i. Bir EKS kümesininki gibi iki nokta üst üste ya da eğik çizgi içeren bir context
adı, adreste kodlanmış olarak yazılır.
