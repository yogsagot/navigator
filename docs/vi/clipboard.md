# Sao chép và dán trong Navigator

Sao chép và dán bên trong một chương trình chạy trong terminal không đơn giản như vẻ ngoài. Navigator không sở hữu
cửa sổ riêng, nên nó không thể trao đổi trực tiếp với bộ nhớ tạm (clipboard) của màn hình nền như một trình soạn thảo
đồ họa. Nó có hai cách để tới được bộ nhớ tạm:

- **Một công cụ bộ nhớ tạm nhỏ** cài trên máy tính của bạn (`xclip` hoặc `xsel` trên X11, `wl-clipboard` trên
  Wayland). Navigator chuyển văn bản cho công cụ đó, và công cụ đặt nó vào bộ nhớ tạm. Đây là cách đáng tin cậy.
- **Terminal của bạn.** Navigator có thể yêu cầu terminal đặt văn bản vào bộ nhớ tạm, hoặc đọc nó ra. Có terminal làm
  việc này, có terminal hỏi bạn trước, và có terminal bỏ qua hoàn toàn yêu cầu đó.

Thêm vào đó, terminal giữ một số phím cho riêng mình, nên một phím dùng để sao chép trong terminal này có thể không
bao giờ tới được Navigator trong terminal khác. Hướng dẫn này giải thích cái gì hoạt động ở đâu, và cách thiết lập để
mọi thứ cứ thế hoạt động.

## Bắt đầu nhanh

1. **Cài một công cụ bộ nhớ tạm.** Xác định loại phiên màn hình nền bạn đang chạy:

   ```sh
   echo $XDG_SESSION_TYPE
   ```

   Sau đó cài công cụ tương ứng:

   | Phiên     | Debian, Ubuntu, Mint          | Fedora                         |
   |-----------|-------------------------------|--------------------------------|
   | `x11`     | `sudo apt install xclip`      | `sudo dnf install xclip`       |
   | `wayland` | `sudo apt install wl-clipboard` | `sudo dnf install wl-clipboard` |

   `xsel` dùng được không kém `xclip`; bạn chỉ cần một trong hai.

2. **Trong trình soạn thảo, dùng Ctrl+C, Ctrl+X và Ctrl+V.** Chúng hoạt động trong mọi terminal đã thử cho tới nay.

3. **Nếu bạn dùng Ghostty**, thêm các dòng này vào `~/.config/ghostty/config` (hoặc `config.ghostty`) rồi khởi động
   lại Ghostty:

   ```
   keybind = ctrl+insert=unbind
   keybind = shift+insert=unbind
   ```

Phần lớn mọi người chỉ cần có vậy. Phần còn lại của hướng dẫn là chi tiết phía sau. Chạy Navigator trên một máy chủ
qua ssh? Xem [Trên máy chủ từ xa qua ssh](#trên-máy-chủ-từ-xa-qua-ssh).

## Phím

Các phím phụ thuộc vào chỗ bạn đang ở trong Navigator.

### Trong trình soạn thảo (F4)

| Để                                         | Nhấn                                |
|--------------------------------------------|-------------------------------------|
| Sao chép                                   | **Ctrl+C**, Ctrl+Ins hoặc Ctrl+Alt+C |
| Cắt                                        | **Ctrl+X**, Shift+Del hoặc Ctrl+Alt+X |
| Dán                                        | **Ctrl+V**, Shift+Ins hoặc Ctrl+Alt+V |
| Xóa khối đã đánh dấu mà không sao chép     | Ctrl+Del                            |

Cả bốn lệnh cũng nằm ở đầu menu **Soạn thảo** (trên thanh menu khi một trình soạn thảo đang hoạt động).

Sao chép và Cắt tác động lên khối đã đánh dấu. Để đánh dấu một khối, giữ Shift trong khi di chuyển con trỏ, hoặc kéo
bằng chuột.

Có ba bộ phím vì không có bộ nào hoạt động ở mọi nơi:

- **Ctrl+Ins / Shift+Del / Shift+Ins** là các phím gốc của DOS Navigator. Một số terminal giữ Ctrl+Ins và Shift+Ins
  cho riêng mình (xem [Ghi chú về terminal](#ghi-chú-về-terminal)).
- **Ctrl+C / Ctrl+X / Ctrl+V** là các phím mọi chương trình khác đều dùng.
- **Ctrl+Alt+C / Ctrl+Alt+X / Ctrl+Alt+V** là bộ dự phòng, phòng khi terminal hoặc màn hình nền của bạn chiếm hai bộ
  kia.

> **Từng dùng DOS Navigator?** Trình soạn thảo của nó dùng Ctrl+C, Ctrl+X và Ctrl+V để sang trang dưới, đưa con trỏ
> xuống và bật/tắt chế độ chèn/ghi đè (các phím WordStar). Navigator dùng chúng cho bộ nhớ tạm thay vào đó. PgDn, Down
> và Ins vẫn làm các việc ấy. Các phím WordStar khác (Ctrl+K…, Ctrl+Q…, Ctrl+E, Ctrl+S, v.v.) mặc định cũng không được
> gán; hãy nạp `keybindings_wordstar.ini` từ *Tùy chọn > Cấu hình > Phím tắt > Nạp* để lấy lại chúng, hoặc
> `keybindings_dn151.ini` để có cả Ctrl+C/X/V của DN.

### Trong dòng nhập của hộp thoại và trên dòng lệnh

| Để       | Nhấn                                                                                                      |
|----------|-----------------------------------------------------------------------------------------------------------|
| Sao chép | Ctrl+Ins: sao chép vùng chọn, hoặc cả dòng nếu không có gì được chọn. Ctrl+C sao chép một vùng chọn.       |
| Cắt      | Shift+Del                                                                                                 |
| Dán      | Shift+Ins hoặc Ctrl+V                                                                                     |

Để chọn văn bản trong một dòng, giữ Shift và di chuyển con trỏ, hoặc kéo bằng chuột.

Trên dòng lệnh dưới các bảng, **Ctrl+E và Ctrl+X đi lùi và đi tới trong lịch sử lệnh**, nên ở đó Ctrl+X không cắt.

### Trong bảng điều khiển (Ctrl+O)

Chọn văn bản bằng cách kéo chuột, hoặc nhấp đúp vào một từ. Sau đó:

| Để       | Nhấn                                                                      |
|----------|---------------------------------------------------------------------------|
| Sao chép | Ctrl+Ins, hoặc Ctrl+C khi không có chương trình nào đang chạy             |
| Dán      | Phím dán riêng của terminal (thường là Ctrl+Shift+V), hoặc nhấp chuột giữa |

Khi một chương trình đang chạy trong bảng điều khiển, Ctrl+C được chuyển tới chương trình đó (thường để dừng nó),
đúng như bạn mong đợi. Văn bản bạn dán cũng được chuyển tới chương trình đang chạy.

### Các cách sao chép khác

- **Máy tính**: nút *Sao chép* (Cổ điển) và *Máy tính > Sao chép* (ở mọi giao diện) đặt kết quả vào bộ nhớ tạm.
- **Chụp màn hình** (Alt+Shift+Ins): di chuyển và đổi kích thước vùng bằng các phím mũi tên và Shift+mũi tên, rồi nhấn
  Enter để sao chép phần màn hình đó dưới dạng văn bản -- hoặc kéo chuột để vẽ vùng, và nó được sao chép khi bạn thả
  nút chuột. Esc hoặc nhấp chuột phải sẽ thoát mà không sao chép.
- **Tổng cột** (Alt+Ins trong trình soạn thảo, khi bật khối dọc): cộng các số trong cột đã đánh dấu và đặt tổng vào
  bộ nhớ tạm.

## Chuột và vùng chọn chính

Trên Linux thực ra có hai bộ nhớ tạm:

- **bộ nhớ tạm** (clipboard), được điền bởi Sao chép và được đọc bởi Dán;
- **vùng chọn chính** (primary selection), được điền chỉ bằng việc chọn văn bản và được dán bằng nút chuột giữa.

Navigator theo cùng quy ước đó. Khi bạn kéo chuột qua văn bản trong trình soạn thảo, bảng điều khiển hoặc một dòng
nhập, văn bản đó trở thành vùng chọn chính, và **nhấp chuột giữa** sẽ dán vùng chọn chính. **Nhấp đúp** chọn một từ.

Vì Navigator tự dùng chuột, nên khi Navigator đang chạy bạn không với tới được tính năng chọn bằng chuột của chính
terminal. Để vẫn dùng được nó (chọn văn bản theo cách của terminal, hoặc mở menu chuột phải của nó), **giữ Shift**
khi kéo hoặc nhấp. Cách này hoạt động trong phần lớn các terminal.

## Lệnh dán riêng của terminal

Terminal của bạn có phím dán riêng, thường là **Ctrl+Shift+V**, và một mục Paste trong menu của nó. Lệnh dán đó do
terminal thực hiện: nó gõ nội dung bộ nhớ tạm của màn hình nền vào Navigator như thể chính bạn gõ. Nó hoạt động bất
kể cài đặt của Navigator ra sao và dù có cài công cụ bộ nhớ tạm hay không.

Đó là lý do việc dán văn bản đã sao chép trong một chương trình khác có thể hoạt động tốt trong khi sao chép *ra khỏi*
Navigator thì không: chiều thứ nhất là việc của terminal, chiều thứ hai là việc của Navigator.

## Cài đặt "Dùng bộ nhớ tạm hệ thống"

**Tùy chọn > Cấu hình > Thiết lập hệ thống > Dùng bộ nhớ tạm hệ thống**

- **Bật** (mặc định): Sao chép đặt văn bản vào bộ nhớ tạm của màn hình nền, nên các chương trình khác có thể dán nó,
  và Dán đọc bộ nhớ tạm của màn hình nền.
- **Tắt**: Navigator giữ một bộ nhớ tạm riêng, như DOS Navigator từng làm. Không gì bạn sao chép ra khỏi Navigator.
  Lệnh dán riêng của terminal (Ctrl+Shift+V) vẫn đưa vào bất cứ thứ gì đang có trong bộ nhớ tạm của màn hình nền.

Dù cài đặt này thế nào, Navigator luôn giữ bản sao riêng của thứ cuối cùng bạn đã sao chép.

## Ghi chú về terminal

Một số terminal giữ phím cho riêng mình trước khi Navigator kịp nhận được, và chúng khác nhau ở chỗ có cho chương
trình dùng bộ nhớ tạm hay không.

| Terminal                                  | Giữ cho riêng mình                            | Cho Navigator dùng bộ nhớ tạm    | Cần làm gì                               |
|-------------------------------------------|-----------------------------------------------|----------------------------------|------------------------------------------|
| **Ghostty**                               | Ctrl+Ins, Shift+Ins, Shift+PgUp/PgDn/Home/End | Sao chép: có. Dán: hỏi bạn trước | Bỏ gán các phím (bên dưới)               |
| **xfce4-terminal, GNOME Terminal, Tilix** | Ctrl+Ins, Shift+Ins (không thể thay đổi)      | Không                            | Cài một công cụ bộ nhớ tạm; dùng Ctrl+C/X/V |
| **PyCharm và các terminal JetBrains khác** | –                                            | Không                            | Cài một công cụ bộ nhớ tạm               |

### Ghostty

Theo mặc định Ghostty dùng **Ctrl+Ins** để sao chép vùng chọn của chính nó và **Shift+Ins** để dán vùng chọn chính,
nên các phím đó không bao giờ tới được Navigator. Nó cũng dùng Shift+PgUp, Shift+PgDn, Shift+Home và Shift+End để
cuộn, trong khi trình soạn thảo cần chúng để đánh dấu văn bản. Thêm đoạn này vào tệp cấu hình của Ghostty rồi khởi
động lại Ghostty (đóng mọi cửa sổ; mở một tab mới là chưa đủ):

```
keybind = ctrl+insert=unbind
keybind = shift+insert=unbind
keybind = shift+page_up=unbind
keybind = shift+page_down=unbind
keybind = shift+home=unbind
keybind = shift+end=unbind
```

Bạn vẫn có thể sao chép và dán trong chính Ghostty bằng Ctrl+Shift+C và Ctrl+Shift+V.

Ghostty xin phép trước khi cho một chương trình *đọc* bộ nhớ tạm. Nếu bạn chưa cài công cụ bộ nhớ tạm, Navigator
không chờ câu trả lời của bạn mà dán bản sao cuối cùng của chính nó. Để Navigator đọc bộ nhớ tạm mà không cần hỏi,
thêm:

```
clipboard-read = allow
```

Để xem Ghostty gán những phím nào, chạy `ghostty +list-keybinds --default`.

### xfce4-terminal, GNOME Terminal, Tilix

Các terminal này đều được xây dựng trên cùng một thư viện (VTE), thư viện tự xử lý **Ctrl+Ins** (sao chép) và
**Shift+Ins** (dán vùng chọn chính). Không có cài đặt nào để trả lại các phím này, vì vậy hãy dùng **Ctrl+C / Ctrl+X
/ Ctrl+V** (hoặc Ctrl+Alt+C / X / V) thay thế.

Chúng cũng bỏ qua yêu cầu dùng bộ nhớ tạm của chương trình, nên **bắt buộc phải có công cụ bộ nhớ tạm** để sao chép
ra khỏi Navigator.

Trong **xfce4-terminal**, hãy mở thêm *Edit > Preferences > Advanced* và bật **Disable all menu access keys** cùng
**Disable menu shortcut key**. Nếu không, terminal sẽ mở các menu riêng của nó khi nhấn Alt+E, Alt+F, Alt+V, Alt+T,
Alt+B, Alt+H và F10, là những phím Navigator dùng. Việc này không liên quan đến bộ nhớ tạm, nhưng đó là điều tiếp theo
bạn sẽ gặp.

### PyCharm và các IDE JetBrains khác

Terminal tích hợp bỏ qua yêu cầu dùng bộ nhớ tạm của chương trình, nên hãy cài một công cụ bộ nhớ tạm. Khi tắt *Dùng
bộ nhớ tạm hệ thống*, việc sao chép và dán bên trong Navigator vẫn hoạt động mà không cần công cụ.

## Khi không có công cụ bộ nhớ tạm

Navigator vẫn hoạt động khi chưa cài công cụ bộ nhớ tạm:

- Sao chép và dán **bên trong Navigator** vẫn hoạt động. Khi không đọc được bộ nhớ tạm của màn hình nền, Navigator dán
  bản sao cuối cùng của chính nó. Lần đầu điều này xảy ra, một thông báo gợi ý cài công cụ bộ nhớ tạm.
- Sao chép **ra khỏi Navigator** sang chương trình khác chỉ hoạt động nếu terminal của bạn chấp nhận yêu cầu (Ghostty
  có; xfce4-terminal, GNOME Terminal và PyCharm thì không).
- Dán **vào Navigator** từ chương trình khác luôn hoạt động bằng phím dán riêng của terminal (Ctrl+Shift+V).

Điểm cần lưu ý là khi đó lệnh Dán của Navigator có thể dán thứ *bạn sao chép lần cuối trong Navigator*, chứ không phải
thứ bạn đã sao chép trong một chương trình khác sau đó.

## Trên máy chủ từ xa qua ssh

Khi bạn chạy Navigator trên một máy khác qua ssh, Navigator chạy *ở đó*, nhưng bộ nhớ tạm bạn muốn lại nằm trên máy
tính *của bạn*. Bản thân một công cụ bộ nhớ tạm trên máy chủ không giúp được gì: máy chủ không có màn hình nền, nên
`xclip` ở đó không có chỗ nào để đặt văn bản. Có ba cách bắc cầu qua khoảng cách này, và bạn có thể dùng nhiều hơn
một cách.

**Sao chép và dán bên trong Navigator luôn hoạt động**, dù bạn thiết lập thế nào. Khi không với tới được bộ nhớ tạm
trên máy tính của bạn, Navigator dán bản sao cuối cùng của chính nó.

### Dán vào: phím dán của terminal

Lệnh dán riêng của terminal (thường là **Ctrl+Shift+V**, hoặc từ menu của nó) gõ bộ nhớ tạm cục bộ của bạn vào phiên
ssh. Nó không cần thiết lập gì và là cách nhanh nhất để đưa văn bản từ máy tính của bạn vào, vì không có gì phải đi
ngược về để lấy. Các phím Dán của chính Navigator chỉ cần cho văn bản bạn đã sao chép bên trong Navigator.

### Sao chép ra: terminal của bạn (OSC 52)

Navigator yêu cầu terminal cục bộ của bạn đặt văn bản đã sao chép vào bộ nhớ tạm, bằng một tính năng của terminal tên
là OSC 52. Yêu cầu này đi theo kết nối ssh như mọi đầu ra khác, nên không cần gì trên máy chủ. Nó có hoạt động hay
không tùy vào terminal **cục bộ** của bạn:

| Terminal                                  | Sao chép ra                                      |
|-------------------------------------------|--------------------------------------------------|
| Ghostty, WezTerm, foot                    | Hoạt động                                        |
| kitty                                     | Hoạt động (`clipboard_control` phải cho phép `write-clipboard`, như mặc định) |
| Alacritty                                 | Hoạt động (`osc52` trong `[terminal]` không được là `Disabled`) |
| xfce4-terminal, GNOME Terminal, Tilix     | Không hỗ trợ; dùng chuyển tiếp X11 (bên dưới)    |
| PyCharm và các terminal JetBrains khác    | Không hỗ trợ                                     |

Để thử terminal của bạn mà không cần Navigator, chạy lệnh này trên máy chủ rồi dán trên máy tính của bạn:

```sh
printf '\e]52;c;%s\a' "$(printf hello | base64)"
```

Nếu `hello` xuất hiện, việc sao chép ra khỏi Navigator cũng hoạt động. Nếu không, terminal của bạn bỏ qua OSC 52.

OSC 52 cũng có thể *đọc* bộ nhớ tạm, nhưng phần lớn terminal từ chối hoặc hỏi bạn trước, vì vậy để dán vào, hãy dùng
phím dán của terminal.

### Cả hai chiều: chuyển tiếp X11

ssh có thể mang các kết nối X11 từ máy chủ về máy tính của bạn. Khi đó máy chủ có một `DISPLAY` dẫn tới màn hình nền
của bạn, và công cụ bộ nhớ tạm của Navigator trên máy chủ với tới được bộ nhớ tạm **của bạn**, cho cả sao chép lẫn
dán, bất kể terminal của bạn hỗ trợ gì.

Bạn cần:

- **Trên máy tính của bạn**: một X server. Mọi màn hình nền X11 đều có; trên Wayland, XWayland đảm nhận việc này và
  dùng chung bộ nhớ tạm với các chương trình Wayland.
- **Trên máy chủ**: `xclip` (hoặc `xsel`) và `xauth` (`sudo apt install xclip xauth`, hoặc `sudo dnf install xclip
  xorg-x11-xauth`), và `X11Forwarding yes` trong `/etc/ssh/sshd_config`, điều mà phần lớn bản phân phối đã đặt sẵn.
  Kiểm tra bằng `sudo sshd -T | grep -i x11forwarding`.

Sau đó kết nối với **`-Y`**:

```sh
ssh -Y user@server
```

Lần đầu, bạn có thể thấy `/usr/bin/xauth: file /home/user/.Xauthority does not exist`. Điều đó vô hại: `xauth` tạo
tệp và thông báo không xuất hiện lại. Để kiểm tra rằng nó hoạt động:

```sh
echo $DISPLAY                            # something like localhost:10.0
echo hello | xclip -selection clipboard  # then paste on your computer
```

Khởi động Navigator từ chính phiên đó, với *Dùng bộ nhớ tạm hệ thống* đang bật. Để chuyển tiếp X11 mỗi lần bạn kết
nối tới máy chủ đó, thêm đoạn này vào `~/.ssh/config` trên máy tính của bạn:

```
Host server
    ForwardX11 yes
    ForwardX11Trusted yes
```

Những điều cần biết:

- **Bảo mật.** `-Y` tin tưởng máy chủ với phiên X của bạn: một chương trình trên đó, hoặc bất kỳ ai có quyền root ở
  đó, có thể đọc các phím bạn gõ, màn hình và bộ nhớ tạm của bạn trong khi bạn đang kết nối. Chỉ dùng nó với máy chủ
  bạn tin cậy. Chỉ dùng `-X` thì máy chủ bị giới hạn, nhưng giới hạn đó cũng có thể ngăn `xclip` đọc bộ nhớ tạm của bạn, nên
  việc dán có thể không hoạt động.
- **Dán có độ trễ ngắn.** Mỗi lần dán, Navigator khởi chạy `xclip` trên máy chủ, công cụ này lấy bộ nhớ tạm của bạn
  qua mạng. Vài trăm mili giây là bình thường qua internet. Phím dán của terminal tránh được chuyến đi về này. Nếu việc
  lấy mất hơn 2 giây, Navigator bỏ cuộc và dán bản sao cuối cùng của chính nó.
- **Một bản sao có thể biến mất khi bạn ngắt kết nối.** `xclip` tiếp tục cung cấp văn bản đã sao chép từ máy chủ, vì
  vậy hãy dán nó vào đâu đó trên máy tính của bạn trước khi đăng xuất nếu bạn cần nó sau đó.

### Trong tmux hoặc screen

Bên trong **tmux**, hãy để tmux chuyển tiếp các yêu cầu sao chép OSC 52 tới terminal của bạn bằng cách thêm dòng này
vào `~/.tmux.conf`:

```
set -g set-clipboard on
```

Chuyển tiếp X11 hoạt động trong tmux miễn là phiên tmux được khởi động từ một phiên ssh có chuyển tiếp. Một phiên tạo
từ trước, hoặc được gắn lại từ một kết nối mới, vẫn giữ `DISPLAY` cũ. Hãy chạy `export DISPLAY=...` với giá trị mới
ở đó, hoặc khởi động Navigator trong một cửa sổ tmux mới.

Nếu một terminal in ra ký tự rác khi bạn sao chép, bạn có thể tắt đường đi qua terminal bằng cách khởi động Navigator
với `NAVKIT_CLIPBOARD=off nav`.

## Khắc phục sự cố

**Sao chép không làm gì cả, hoặc văn bản không tới được các chương trình khác.**
Chưa cài công cụ bộ nhớ tạm, và terminal của bạn bỏ qua yêu cầu của Navigator. Hãy cài `xclip` hoặc `wl-clipboard`
(xem [Bắt đầu nhanh](#bắt-đầu-nhanh)).

**Dán ra văn bản cũ, không phải thứ tôi vừa sao chép trong một chương trình khác.**
Navigator không đọc được bộ nhớ tạm của màn hình nền và đã dùng bản sao cuối cùng của chính nó. Hãy cài một công cụ
bộ nhớ tạm. Trong Ghostty bạn cũng có thể đặt `clipboard-read = allow`. Cho tới lúc đó, hãy dùng phím dán của terminal
(Ctrl+Shift+V).

**Shift+Ins dán ra thứ khác với Ctrl+V.**
Terminal của bạn đã bắt Shift+Ins và dán *vùng chọn chính* (văn bản cuối cùng bạn tô chọn ở bất kỳ đâu) thay vì bộ
nhớ tạm. Trong Ghostty, hãy bỏ gán nó như trình bày ở trên. Trong xfce4-terminal và GNOME Terminal, hãy dùng Ctrl+V.

**Một phím hoàn toàn không làm gì.**
Có lẽ terminal hoặc màn hình nền của bạn giữ phím đó. Từ một bản lấy mã nguồn Navigator, bạn có thể xem thực sự cái
gì tới được:

```sh
./venv/bin/python tools/keyprobe.py
```

Nhấn phím đó. Nếu không có gì được in ra, terminal đã giữ nó. Nhấn `q` hai lần để thoát. Hãy dùng một phím khác trong
số các phím liệt kê ở trên, hoặc gán phím của riêng bạn (phần tiếp theo).

**Qua ssh, văn bản đã sao chép không bao giờ tới được máy tính của tôi.**
Máy chủ không có màn hình nền, và terminal cục bộ của bạn bỏ qua OSC 52. Hãy dùng chuyển tiếp X11 (`ssh -Y`), hoặc
một terminal hỗ trợ OSC 52; xem [Trên máy chủ từ xa qua ssh](#trên-máy-chủ-từ-xa-qua-ssh).

**Qua ssh, việc dán mất một lúc.**
Với chuyển tiếp X11, mỗi lần dán đều lấy bộ nhớ tạm của bạn qua mạng. Hãy dùng phím dán của terminal (Ctrl+Shift+V)
cho văn bản từ máy tính của bạn; nó không cần chuyến đi về đó.

**Nó hoạt động trong terminal này mà không hoạt động trong terminal khác.**
Điều đó là bình thường. Hãy xem terminal đó trong [Ghi chú về terminal](#ghi-chú-về-terminal).

## Đổi phím

Mọi phím đều do bạn thay đổi trong **Tùy chọn > Cấu hình > Phím tắt**, hoặc trong
`~/.config/navigator/keybindings.ini`. Một lệnh có thể có nhiều phím, phân cách bằng dấu phẩy:

```ini
clipboard_cut = shift+delete, ctrl+x, ctrl+alt+x
clipboard_copy = ctrl+insert, ctrl+c, ctrl+alt+c
clipboard_paste = shift+insert, ctrl+v, ctrl+alt+v
```

Ở cùng một nơi, một phím chỉ có thể thuộc về một lệnh. Để giao Ctrl+C cho việc khác trong trình soạn thảo, trước hết
hãy gỡ nó khỏi `clipboard_copy`.

Navigator ghi tệp này cùng toàn bộ giá trị mặc định khi khởi động lần đầu, và giữ những gì được ghi ở đó. Nếu tệp của
bạn cũ hơn một thay đổi trong các giá trị mặc định, nó vẫn giữ các phím cũ của bạn. Hãy chọn lệnh trong hộp thoại Phím
tắt và nhấn **Mặc định** để lấy các phím mới.
