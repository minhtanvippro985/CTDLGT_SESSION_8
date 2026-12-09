"""Bỏ mọi bài của một ca sĩ khỏi danh sách phát: danh sách liên kết đơn, mỗi node giữ chuỗi "MÃ_BÀI - TÊN_BÀI - CA_SĨ"."""


class Node:
    def __init__(self, value, next=None):
        self.value = value
        self.next = next


class ArtistPlaylist:
    def __init__(self):
        self.head = None    # bài đầu danh sách phát
        self.tail = None    # bài cuối danh sách phát
        self.size = 0       # số bài

    def add_song(self, code, title, artist):
        clean_code = code.strip().upper()
        clean_title = title.strip()
        clean_artist = artist.strip().title()
        song_str = f"{clean_code} - {clean_title} - {clean_artist}"

        new_node = Node(song_str)
        if self.tail is None:
            self.head = new_node
            self.tail = new_node
        else:
            self.tail.next = new_node
            self.tail = new_node
        self.size += 1
        return f"Đã thêm: {song_str}"

    def count_by_artist(self, artist):
        target_artist = artist.strip().title()
        count = 0
        curr = self.head
        while curr is not None:
            parts = curr.value.split(" - ")
            if len(parts) >= 3 and parts[2].strip().title() == target_artist:
                count += 1
            curr = curr.next
        return count

    def remove_by_artist(self, artist):
        target_artist = artist.strip().title()
        prev = None
        curr = self.head
        removed_count = 0

        while curr is not None:
            parts = curr.value.split(" - ")
            if len(parts) >= 3 and parts[2].strip().title() == target_artist:
                removed_count += 1
                self.size -= 1
                if prev is None:
                    self.head = curr.next
                else:
                    prev.next = curr.next
                curr = curr.next
            else:
                prev = curr
                curr = curr.next

        if self.head is None:
            self.tail = None
        else:
            self.tail = prev
            if self.tail is not None:
                self.tail.next = None

        if removed_count == 0:
            return f"Không có bài nào của {target_artist}."
        return f"Đã bỏ {removed_count} bài của {target_artist}."

    def to_lines(self):
        if self.head is None:
            return ["Danh sách phát đang trống."]
        lines = []
        index = 1
        curr = self.head
        while curr is not None:
            lines.append(f"{index}. {curr.value}")
            index += 1
            curr = curr.next
        return lines


if __name__ == "__main__":
    playlist = ArtistPlaylist()
    print(playlist.add_song("ZM001", "Bình minh trên phố", "Hoàng Lan"))
    print(playlist.add_song("  zm002 ", " Mưa đêm ", "  hoàng lan "))
    print(playlist.add_song("ZM003", "Đường về nhà", "Minh Khôi"))
    print(playlist.add_song("ZM004", "Phố cũ", "Hoàng Lan"))
    print(playlist.add_song("ZM005", "Gió qua thềm", "Thu An"))
    print(playlist.add_song("ZM006", "Ngày nắng", "Thu An"))
    print("Số bài của Hoàng Lan:", playlist.count_by_artist(" HOÀNG LAN "))
    print(playlist.remove_by_artist("hoàng lan"))
    for line in playlist.to_lines():
        print(line)
    print(playlist.remove_by_artist("Hoàng Lan"))
    print(playlist.remove_by_artist("Thu An"))
    print("Số bài:", playlist.size, "| bài cuối:", playlist.tail.value)
    print(playlist.add_song("ZM007", "Đêm thành phố", "Minh Khôi"))
    print(playlist.remove_by_artist("minh khôi"))
    for line in playlist.to_lines():
        print(line)
