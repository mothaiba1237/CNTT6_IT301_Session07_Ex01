class Node:
    def __init__(self, value, next=None):
        self.value = value
        self.next = next


class Playlist:
    def __init__(self):
        self.head = None    # Bài hát đầu tiên
        self.tail = None    # Bài hát cuối cùng
        self.size = 0       # Số lượng bài hát

    def add_first(self, code):
        """Chèn bài hát vào đầu danh sách phát."""
        node = Node(code, self.head)
        self.head = node

        # Nếu danh sách rỗng, node mới cũng là node cuối.
        if self.tail is None:
            self.tail = node

        # Tăng số lượng bài hát.
        self.size += 1

    def add_last(self, code):
        """Thêm bài hát vào cuối danh sách phát."""
        node = Node(code)

        if self.head is None:
            # Danh sách rỗng: node mới vừa là đầu vừa là cuối.
            self.head = node
            self.tail = node
        else:
            # Nối node mới vào cuối danh sách.
            self.tail.next = node

            # Cập nhật tail tới node mới.
            self.tail = node

        # Tăng số lượng bài hát.
        self.size += 1

    def to_text(self):
        """Chuyển danh sách phát thành chuỗi."""
        parts = []
        current = self.head

        while current is not None:
            parts.append(current.value)
            current = current.next

        return " -> ".join(parts + ["None"])


if __name__ == "__main__":
    # Tạo danh sách phát chính.
    playlist = Playlist()

    # Thêm ba bài hát vào cuối.
    playlist.add_last("ZM001")
    playlist.add_last("ZM002")
    playlist.add_last("ZM003")

    # Thêm bài phát tiếp theo vào đầu.
    playlist.add_first("ZM000")

    print("Danh sách phát:", playlist.to_text())
    print("Bài cuối danh sách:", playlist.tail.value)
    print("Số bài:", playlist.size)

    # Tạo danh sách buổi sáng.
    morning = Playlist()
    morning.add_first("ZM010")
    morning.add_last("ZM011")

    print("Danh sách buổi sáng:", morning.to_text())
