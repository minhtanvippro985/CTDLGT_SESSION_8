# Phân tích và thiết kế: bỏ mọi bài của một ca sĩ

## 1. Phân tích Input / Output

Danh sách phát lưu chuỗi "MÃ_BÀI - TÊN_BÀI - CA_SĨ" trong các node của danh sách liên kết đơn.

| Chức năng | Đầu vào | Trả về/Thay đổi |
|---|---|---|
| add_song(code, title, artist) | Ba chuỗi: mã, tên bài, tên ca sĩ | Chuẩn hóa dữ liệu rồi thêm node vào tail; trả về Đã thêm: <bài>. size tăng 1. Nếu danh sách rỗng thì head và tail cùng trỏ node mới. |
| count_by_artist(artist) | Tên ca sĩ dạng chuỗi | Số nguyên số bài trùng ca sĩ sau khi chuẩn hóa. Trả về 0 nếu không tìm thấy hoặc danh sách rỗng. |
| remove_by_artist(artist) | Tên ca sĩ dạng chuỗi | Trả về Đã bỏ k bài của <tên chuẩn hóa>. khi gỡ được k bài; nếu k = 0 thì trả về Không có bài nào của <tên chuẩn hóa>. |
| to_lines() | Không có | Danh sách các dòng đánh số từ 1 theo thứ tự node. Trả về ["Danh sách phát đang trống."] khi head là None. |

Các tên ca sĩ nhập vào được loại bỏ khoảng trắng hai đầu rồi chuyển bằng .title(); mã bài được bỏ khoảng trắng rồi chuyển hoa. Việc chuẩn hóa ở cả lúc thêm, đếm và gỡ giúp các cách viết hoa/thường khác nhau khớp nhau.

## 2. Thiết kế bỏ bài của một ca sĩ

- Giữ hai con trỏ prev (node giữ cuối cùng trước node đang xét) và curr (node đang xét).
- Nếu curr không trùng ca sĩ: giữ node đó, cập nhật prev = curr, sau đó curr = curr.next.
- Nếu curr trùng ca sĩ:
  - Tăng removed_count, giảm size.
  - Khi prev is None, node trùng đang ở đầu danh sách nên đặt head = curr.next.
  - Khi prev tồn tại, đặt prev.next = curr.next để bỏ node khỏi danh sách.
  - Quan trọng: sau khi gỡ, không thay đổi prev và đặt curr = curr.next để kiểm tra ngay cả node liền kề.
- Sau duyệt, nếu head is None thì tail = None. Ngược lại, tail = prev và tail.next = None, vì prev luôn là node giữ cuối cùng. Điều này xử lý đúng khi bài bị gỡ ở cuối.

## 3. Chạy tay: bỏ bài của Hoàng Lan

Danh sách ban đầu:

ZM001(Hoàng Lan) -> ZM002(Hoàng Lan) -> ZM003(Minh Khôi) -> ZM004(Hoàng Lan) -> ZM005(Thu An) -> ZM006(Thu An) -> None

| Bước | Node đang xét | Tác dụng | Kết quả đầu/cuối |
|---|---|---|---|
| 1 | ZM001 | Gỡ đầu; head = ZM002 | ZM002 -> ZM003 -> ZM004 -> ZM005 -> ZM006 |
| 2 | ZM002 | Gỡ node mới ở đầu; curr chuyển sang ZM003 | ZM003 -> ZM004 -> ZM005 -> ZM006 |
| 3 | ZM003 | Giữ node; prev = ZM003 | ZM003 giữ nguyên |
| 4 | ZM004 | Gỡ giữa danh sách; prev.next = ZM005 | ZM003 -> ZM005 -> ZM006 |
| 5 | ZM005 | Giữ node; prev = ZM005 | ZM003 -> ZM005 -> ZM006 |
| 6 | ZM006 | Giữ node; prev = ZM006 | tail = ZM006, kết thúc duyệt |

Sau bước gỡ ZM004, ZM005 được duyệt bình thường mà không cần quay lại từ đầu. Kết thúc, prev là ZM006 nên tail trỏ đúng node cuối.

## 4. Mã giả của remove_by_artist

text
target <- chuẩn_hóa(artist)
prev <- None
curr <- head
removed_count <- 0

trong khi curr khác None:
    nếu ca_sĩ(curr) bằng target:
        removed_count <- removed_count + 1
        size <- size - 1
        nếu prev bằng None:
            head <- curr.next
        ngược lại:
            prev.next <- curr.next
        curr <- curr.next
    ngược lại:
        prev <- curr
        curr <- curr.next

nếu head bằng None:
    tail <- None
ngược lại:
    tail <- prev
    tail.next <- None

nếu removed_count bằng 0:
    trả về "Không có bài nào của " + target
trả về "Đã bỏ " + removed_count + " bài của " + target


Khi danh sách rỗng, vòng lặp không chạy; head đã là None, do đó đặt tail = None và thông báo không tìm thấy ca sĩ.

## 5. Độ phức tạp

| Chức năng | Thời gian | Lý do |
|---|---|---|
| add_song | O(1) | Thêm trực tiếp sau tail, không duyệt. |
| count_by_artist | O(n) | Phải duyệt tối đa toàn bộ danh sách. |
| remove_by_artist | O(n) | Duyệt danh sách một lần và gỡ node trực tiếp; mỗi node chỉ được xét một lần. |
| to_lines | O(n) | Duyệt mỗi node để tạo một dòng. |

Nếu thay vì gỡ trực tiếp, thực hiện lặp tìm một node rồi xóa cho mỗi bài, thao tác tìm trong trường hợp xấu nhất có thể mất O(n). Với k bài bị gỡ, tổng chi phí có thể lên tới O(nk), và trong trường hợp cả danh sách bị gỡ là O(n²). Giải pháp duyệt một lần và gỡ trực tiếp chỉ tốn O(n).
