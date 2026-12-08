## 1. Phân tích lỗi mã cũ

### 1.1. Sau add_last("ZM001")

Ban đầu danh sách rỗng:

- head = None
- tail = None
- size = 0

Sau khi thêm ZM001:

```text
head
 |
 v
ZM001 -> None
 ^
 |
tail

size = 1
```

Node đầu tiên vừa là head vừa là tail.

### 1.2. Sau add_last("ZM002")

Mã cũ nối ZM002 vào sau ZM001 nhưng không cập nhật tail.

```text
head
 |
 v
ZM001 -> ZM002 -> None
 ^
 |
tail

size = 2
```

Tail vẫn trỏ tới ZM001, không phải ZM002.

### 1.3. Sau add_last("ZM003")

Mã cũ tiếp tục thực hiện:

```python
self.tail.next = node
```

Vì tail vẫn trỏ tới ZM001 nên liên kết tới ZM002 bị ghi đè.

```text
head
 |
 v
ZM001 -> ZM003 -> None
 ^
 |
tail

size = 3
```

ZM002 không còn node nào trong danh sách trỏ tới nên bị mất khỏi danh sách phát.

### 1.4. Cách sửa add_last()

Sau khi nối node mới vào cuối, cần cập nhật tail:

```python
self.tail.next = node
self.tail = node
```

Dòng thứ hai giúp tail luôn trỏ tới node cuối cùng.

### 1.5. Lỗi khi add_first("ZM010")

Khi danh sách morning đang rỗng, mã cũ chỉ cập nhật head mà không cập nhật tail.

```text
head
 |
 v
ZM010 -> None

tail = None
size = 0
```

Khi gọi add_last("ZM011"), chương trình chạy:

```python
self.tail.next = node
```

Nhưng tail đang là None nên xuất hiện lỗi:

```text
AttributeError: 'NoneType' object has no attribute 'next'
```

Cách sửa: Trong add_first(), nếu tail đang là None thì gán tail bằng node mới.

### 1.6. Lỗi size

Trong mã cũ:

- add_last() có tăng size.
- add_first() quên tăng size.

Vì vậy thêm ZM000 nhưng size vẫn bằng 3 thay vì 4.

Cách sửa: Thêm `self.size += 1` vào cả hai phương thức.

---

## 2. Kết quả sau khi sửa

### 2.1. Danh sách playlist

Thực hiện:

```python
playlist.add_last("ZM001")
playlist.add_last("ZM002")
playlist.add_last("ZM003")
playlist.add_first("ZM000")
```

Sơ đồ:

```text
head
 |
 v
ZM000 -> ZM001 -> ZM002 -> ZM003 -> None
                              ^
                              |
                             tail

size = 4
```

Kết quả:

```text
Danh sách phát: ZM000 -> ZM001 -> ZM002 -> ZM003 -> None
Bài cuối danh sách: ZM003
Số bài: 4
```

### 2.2. Danh sách morning

Thực hiện:

```python
morning.add_first("ZM010")
morning.add_last("ZM011")
```

Sơ đồ:

```text
head
 |
 v
ZM010 -> ZM011 -> None
          ^
          |
         tail

size = 2
```

Kết quả:

```text
Danh sách buổi sáng: ZM010 -> ZM011 -> None
```

---

## 3. Độ phức tạp Big-O

| Phương thức | Big-O | Giải thích |
|---|---|---|
| add_first() | O(1) | Chỉ tạo node và cập nhật con trỏ |
| add_last() | O(1) | Có tail nên không cần duyệt danh sách |
| to_text() | O(n) | Duyệt toàn bộ danh sách để tạo chuỗi |

Trong đó n là số lượng bài hát.

Cả add_first() và add_last() đều là O(1) vì mỗi phương thức chỉ thực hiện một số thao tác cố định, không phụ thuộc số lượng node.

---

