# Phân tích lỗi: nút "Bài trước" và "Bài tiếp theo"

## 1. current ở đâu sau play_first() và next_song()? prev_song() hiện tại dời theo liên kết nào?

Sau play_first(), current trỏ tới ZM001 (self.head). Gọi next_song() một lần thì current trỏ tới ZM002. Trong mã legacy, prev_song() lại gán current = current.next, nên nó dời sai hướng theo liên kết next (về phía sau), không đi theo prev.

## 2. Dòng lệnh cần sửa trong prev_song

Cần thay dòng:

python
self.current = self.current.next


bằng:

python
self.current = self.current.prev


## 3. Lần bấm "Bài trước" thứ hai: current thành gì? Vì sao AttributeError?

Sau lần bấm đầu tiên ở ZM002, prev_song() sai lại để current ở ZM003. Ở lần bấm thứ hai, ZM003 có next = None, nên mã legacy gán current = None. Dòng return "Đang phát: " + self.current.value truy cập .value trên None và phát sinh AttributeError: 'NoneType' object has no attribute 'value'.

## 4. Vì sao phải kiểm tra biên trước khi dời current?

Việc kiểm tra biên trước khi gán bảo toàn current tại bài hiện tại. Nếu kiểm tra sau khi gán None, con trỏ đã mất bài đang phát và không thể đọc prev/next/value để biết vị trí cũ; vì vậy phải kiểm tra current.next hoặc current.prev trước khi dời current.

## 5. Điều kiện "đang ở bài cuối", "đang ở bài đầu" chỉ dùng current

Chỉ cần dùng current:

python
if self.current.next is None:
    # đang ở bài cuối

if self.current.prev is None:
    # đang ở bài đầu


Cách này không phụ thuộc vào head hoặc tail.

## 6. Trình phát mới mở: current là gì? next_song() báo lỗi gì?

Trình phát mới mở có current = None. next_song() trong mã legacy thực hiện self.current.next trước, nên truy cập .next trên None và xảy ra AttributeError: 'NoneType' object has no attribute 'next'.

## 7. play_first() khi danh sách chưa có bài: hiện tại làm gì, sửa thế nào?

Trong mã legacy, play_first() gán self.current = self.head, tức None, rồi truy cập self.current.value, nên cũng gây AttributeError. Cần kiểm tra self.head is None trước; nếu trống thì trả đúng thông báo Danh sách phát đang trống..

## 8. Số bước mỗi lần bấm nút; nếu là danh sách liên kết đơn thì nút "Bài trước" tốn bao nhiêu?

Với danh sách liên kết đôi, mỗi lần bấm next_song() hoặc prev_song() chỉ theo một liên kết next hoặc prev, nên mất O(1) bước, không phụ thuộc số bài. Với danh sách liên kết đơn, không có prev; để lùi cần duyệt từ head đến node đứng ngay trước current, nên tốn O(n) bước. Cụ thể, danh sách 3.000 bài có thể phải duyệt tới 2.999 nút trong trường hợp lùi từ bài cuối.

## Bảng trạng thái (nên điền)

| Thao tác | current trước | current sau | Thông báo trả về |
|---|---|---|---|
| play_first() | None | ZM001 | Đang phát: ZM001 |
| next_song() | ZM001 | ZM002 | Đang phát: ZM002 |
| prev_song() | ZM002 | ZM001 | Đang phát: ZM001 |
| prev_song() | ZM001 | ZM001 | Đã ở bài đầu, không thể lùi. |
| next_song() ở ZM003 | ZM003 | ZM003 | Đã ở bài cuối, không thể chuyển tiếp. |
