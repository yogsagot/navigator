# Ứng dụng IRC

![Cửa sổ của một mạng IRC: một thẻ cho trạng thái, cho mỗi kênh và mỗi cuộc trò chuyện riêng, các dòng của kênh với danh sách thành viên bên cạnh, và dòng để gõ](shots/irc-channel.svg)

Ứng dụng IRC trò chuyện trên IRC như mIRC: mỗi mạng một cửa sổ, với một thẻ cho trạng thái của mạng và một thẻ cho mỗi kênh
và mỗi cuộc trò chuyện riêng (*query*). Thành viên của kênh được liệt kê bên cạnh các dòng của kênh, và những gì gõ vào dòng
dưới cùng được nói trong thẻ đang hiện, hoặc được thực hiện nếu đó là một `/command`.
*Tiện ích > Các plugin > Ứng dụng IRC* có:

| Mục | Tác dụng |
|---|---|
| *Kết nối...* | Một mạng đã lưu, hoặc một máy chủ gõ vào (`irc.example.net`, `irc.example.net:6667`, `irc.example.net:+6697`) với biệt danh sẽ dùng |
| *Mạng...* | Các mạng đã lưu: máy chủ, biệt danh, mật khẩu và các kênh chúng vào |
| *Truyền tệp* | Các tệp đã nhận và gửi qua DCC, mỗi tệp đã đi được bao xa hoặc kết thúc ra sao |

Một mạng đã mở thì được đưa lên trước chứ không mở lại. Máy chủ gõ vào không có cổng được kết nối bằng TLS ở cổng 6697;
`+` trước một cổng yêu cầu TLS ở cổng đó, và 6697 cùng 7000 luôn dùng TLS.

## Cửa sổ IRC

Các thẻ nằm ở dòng trên cùng: trạng thái của mạng trước, rồi đến các kênh và cuộc trò chuyện riêng theo thứ tự mở. Thẻ có gì
mới được đánh dấu; kênh mà ứng dụng không còn ở trong được hiện trong ngoặc. Dòng dưới các thẻ là chủ đề của kênh, hoặc ở
trạng thái là máy chủ và độ trễ của nó.

| Phím | Tác dụng |
|---|---|
| `Enter` | Nói những gì đã gõ, hoặc thực hiện `/command` |
| `Up`, `Down` | Những gì đã gõ trước đây trong thẻ này |
| `Tab` | Hoàn thành từ trước con trỏ: một biệt danh (ai nói gần nhất trước; ở đầu dòng thì thêm `: ` sau), một `#channel` hoặc một `/command`. `Tab` lần nữa đưa ra cái tiếp theo |
| `PgUp`, `PgDn` | Cuộn các dòng; khi đã cuộn lên, những gì đến được đếm ở góc dưới bên phải |
| `Ctrl+End` | Trở về dòng mới nhất |
| `Ctrl+Tab`, `Ctrl+Shift+Tab` | Thẻ tiếp theo, thẻ trước |
| `Alt+1`...`Alt+9` | Thẻ có số đó |
| `Ctrl+W` | Đóng thẻ: rời kênh, quên cuộc trò chuyện riêng; ở trạng thái thì đóng cửa sổ |

Mỗi thẻ giữ những gì đang gõ dở trong nó. Thực đơn *IRC* của cửa sổ có *Vào kênh...*, *Mở trò chuyện riêng...*,
*Biệt danh...*, *Vắng mặt*, *Danh sách kênh*, các thẻ, *Nhắn riêng* và *Whois biệt danh* cho biệt danh dưới con trỏ của danh
sách, *Kết nối lại*, *Ngắt kết nối* và *Đóng*; `Enter` trên một biệt danh trong danh sách mở cuộc trò chuyện riêng với người đó.
Đóng một cửa sổ đang kết nối thì được hỏi trước, rồi rời mạng với lời chào khi thoát.

Dòng không bắt đầu bằng `/` được nói vào thẻ. Các lệnh dưới đây là của chính ứng dụng; lệnh khác được gửi tới máy chủ đúng như
đã gõ (`/knock #channel` là `KNOCK #channel`), và `//text` nói văn bản, kể cả dấu gạch chéo.

| Lệnh | Tác dụng |
|---|---|
| `/join #channel [key]` | Vào một kênh (có thể bỏ `#`); nhiều kênh thì cách nhau bằng dấu phẩy |
| `/part [#channel] [reason]` | Rời kênh |
| `/msg nick text`, `/query nick [text]` | Nói riêng; `/query` mở thẻ của nó |
| `/me text` | Một hành động: *\* me vẫy tay* |
| `/notice target text`, `/ctcp nick command` | Một thông báo, một truy vấn CTCP (`VERSION`, `PING`, `TIME`) |
| `/nick newnick` | Đổi biệt danh |
| `/topic [text]` | Hiện hoặc đặt chủ đề của kênh |
| `/kick nick [reason]`, `/ban nick`, `/kb nick [reason]` | Đá, cấm (biệt danh thành `nick!*@*`), cả hai |
| `/op`, `/deop`, `/voice`, `/devoice nick...` | Cho hoặc lấy lại `@` và `+` |
| `/mode [target] modes`, `/invite nick [#channel]` | Chế độ; một lời mời |
| `/whois nick`, `/names [#channel]`, `/list [mask]` | Ai đó là ai; ai đang ở trong kênh; các kênh của máy chủ |
| `/away [text]`, `/back` | Vắng mặt với một lời nhắn, và trở lại |
| `/dcc send nick [file]`, `/dcc chat nick` | Gửi một tệp, mời trò chuyện (xem *DCC* bên dưới) |
| `/clear`, `/close` | Làm trống thẻ (ở đây, không phải nhật ký của nó); đóng thẻ |
| `/quit [reason]` | Rời mạng; cửa sổ vẫn còn |
| `/raw line` | Gửi một dòng tới máy chủ đúng như nó là |

Chữ đậm và màu người khác gửi được hiện như mIRC hiện chúng (cài đặt *Hiện màu mIRC* tắt chúng đi). Để gửi chúng, gõ `%B`
cho chữ đậm, `%C` và một số màu cho màu (`%C4red`), `%I` chữ nghiêng, `%U` gạch chân, `%R` đảo màu, `%O` để kết thúc tất cả,
và `%%` cho dấu phần trăm: `Ctrl+B` và `Ctrl+K` là phím của chính Navigator.

Dòng nhắc tới biệt danh, hoặc một trong các *Từ nổi bật*, là một lần nổi bật: nó được tô như vậy, thẻ của nó được đánh dấu,
chuông của terminal reo, và khi terminal không ở phía trước thì một thông báo trên desktop cho biết. Tin nhắn riêng cũng được
tính là nổi bật.

## Mạng

*Mạng...* liệt kê các mạng đã lưu, trong `networks.toml` ở thư mục dữ liệu của plugin
(`~/.local/share/navigator/plugin-data/irc/`). *Thêm...* và *Sửa...* mở một mạng:

- *Máy chủ*: thử lần lượt, cách nhau bằng dấu phẩy, viết như *Kết nối...* nhận.
- *Biệt danh* và *Biệt danh dự phòng*: biệt danh được dùng, và những biệt danh thử khi nó đã bị dùng (sau đó là biệt danh
  thêm `_`). Để trống thì biệt danh là của cài đặt *Biệt danh*.
- *Tên người dùng*, *Tên thật*: những gì `WHOIS` hiện ra.
- *SASL*: đăng nhập vào dịch vụ của mạng trước khi vào bất cứ đâu -- *PLAIN* với *Tài khoản* (nếu không thì biệt danh) và
  mật khẩu của nó, hoặc *EXTERNAL* với *Chứng chỉ* của ứng dụng (một tệp PEM kèm khóa của nó, mà TLS cũng đưa ra).
- *Mật khẩu máy chủ*, *Mật khẩu SASL* và *Mật khẩu NickServ*: được giữ trong keyring của máy, không bao giờ trong tệp. Không có
  keyring thì không giữ gì, và mật khẩu SASL và NickServ được hỏi khi kết nối tới mạng.
- *Tự vào kênh*: các kênh vào sau khi kết nối, cách nhau bằng dấu phẩy; `#channel key` cho kênh có khóa.
- *Lệnh*: được gõ sau khi kết nối, trước khi vào kênh: `/mode me +x; /msg HostServ ON`, cách nhau bằng `;`.
- *Đăng nhập NickServ*: `IDENTIFY` được gửi tới NickServ sau khi kết nối, cho mạng không có SASL.
- *Kết nối khi khởi động*: kết nối khi Navigator khởi động (khi cài đặt *Kết nối khi khởi động* được bật).

Kết nối bị rớt được tạo lại sau một khoảng chờ dài dần mỗi lần, và các kênh đã vào được vào lại. Máy chủ im lặng hai phút thì
được hỏi xem nó còn đó không; im thêm hai phút nữa thì rời nó và kết nối lại. Những gì gửi đi theo nhịp của máy chủ, nên một
đoạn dán dài không bị coi là spam.

*Tùy chọn > Lưu desktop* giữ cửa sổ của mỗi mạng và các thẻ của nó: tải desktop sẽ kết nối lại và vào lại các kênh.

## Nhật ký

Các dòng của mỗi thẻ được ghi vào `logs/NETWORK/TAB/YYYY-MM-DD.log` trong thư mục dữ liệu của plugin, dạng văn bản thuần mỗi
dòng một mục -- `12:00:05 <ada> morning all` -- mà `F3` hiển thị được. Khi một thẻ mở lại, các dòng cuối của nó được đọc lại từ
nhật ký, phía trên một dòng *Các dòng từ nhật ký*. *Ghi nhật ký mỗi thẻ* tắt nhật ký.

## DCC

DCC gửi tệp, và trò chuyện, trực tiếp giữa hai ứng dụng, không qua máy chủ.

- Một tệp được mời gửi sẽ được hỏi, kèm tên và kích thước. Khi chấp nhận, nó vào *Thư mục tải về* -- nếu không thì thư mục
  tải về của desktop, nếu không nữa thì `downloads` trong thư mục dữ liệu của plugin --, dưới một tên khác khi đã có tệp
  trùng tên; khi có một tệp ngắn hơn cùng tên, phần còn lại của nó được yêu cầu.
- `/dcc send nick file`, hoặc *Gửi qua IRC DCC...* trên một tệp trong thực đơn chuột phải của bảng, mời gửi một tệp;
  chỉ `/dcc send nick` thì hỏi tệp nào, tệp dưới con trỏ của bảng được đưa ra trước.
- `/dcc chat nick`, hoặc một lời mời trò chuyện đã chấp nhận, mở một thẻ tên `=nick`, nơi những gì gõ vào đi thẳng tới người kia.
- *Truyền tệp* liệt kê mọi lần truyền: nhận (`<-`) hay gửi (`->`), được bao nhiêu, nhanh thế nào, hoặc kết thúc ra sao. `Del`
  hủy lần truyền dưới con trỏ.

Khi ở sau router, ứng dụng bên kia phải tới được ứng dụng này: đặt *Cổng DCC* (`5000-5010`) và chuyển tiếp chúng tới máy tính
này, và đặt *Địa chỉ DCC* là địa chỉ mà bên ngoài nhìn thấy.

## Cài đặt

*Tùy chọn > Cài đặt > Ứng dụng IRC* có *Biệt danh* và *Tên thật* mặc định, *Lời chào khi thoát*, *Từ nổi bật* (cách nhau bằng
dấu phẩy), cách hiện giờ của mỗi dòng (*Giờ hiển thị dạng*, như `%H:%M`; để trống thì không hiện), số dòng mỗi thẻ giữ lại,
và các công tắc: *Hiện màu mIRC*, *Chuông khi nổi bật*, *Thông báo khi nổi bật*, *Ghi nhật ký mỗi thẻ* và *Kết nối khi khởi
động*; cùng *Thư mục tải về*, *Cổng DCC* và *Địa chỉ DCC* của DCC.
