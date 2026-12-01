# PHÂN TÍCH LỖI – BÀI 04: HÀM ĐỆ QUY TIẾT KIỆM

## 1. Phân tích lỗi TypeError

Với dữ liệu:

- Số dư ban đầu: 1.000.000đ
- Mục tiêu: 5.000.000đ
- Tiền góp mỗi tháng: 800.000đ

Quá trình gọi hàm:

| Tầng | Số dư | Kết quả |
|---|---:|---|
| 1 | 1.000.000đ | Gọi tầng tiếp theo |
| 2 | 1.800.000đ | Gọi tầng tiếp theo |
| 3 | 2.600.000đ | Gọi tầng tiếp theo |
| 4 | 3.400.000đ | Gọi tầng tiếp theo |
| 5 | 4.200.000đ | Gọi tầng tiếp theo |
| 6 | 5.000.000đ | Trả về 0 |

**Nguyên nhân lỗi:**

Ở dòng:

```python
months_to_goal(balance + monthly, goal, monthly) + 1
```

Hàm đã gọi đệ quy nhưng quên từ khóa `return`.

Do đó, tầng có số dư 4.200.000đ tính được kết quả 1 nhưng không trả kết quả đó về tầng trước. Python mặc định trả về `None`.

Khi tầng trước thực hiện phép tính `None + 1`, chương trình phát sinh:

```text
TypeError: unsupported operand type(s) for +: 'NoneType' and 'int'
```

**Cách sửa:** Phải thêm `return` trước lời gọi đệ quy.

## 2. Phân tích điều kiện cơ sở

Với dữ liệu:

- Số dư: 0đ
- Mục tiêu: 1.000.000đ
- Tiền góp: 300.000đ

Điều kiện cũ:

```python
if balance == goal:
    return 0
```

Điều kiện này không bao giờ đúng vì số dư có thể tăng từ 900.000đ lên 1.200.000đ mà không bằng chính xác 1.000.000đ.

Khi đó chương trình tiếp tục gọi đệ quy mãi và gây lỗi `RecursionError`.

**Cách sửa:**

```python
if balance >= goal:
    return 0
```

Như vậy, khi số dư bằng hoặc vượt mục tiêu, hàm đều dừng đúng cách.

## 3. Phân tích trường hợp góp 0đ hoặc số âm

Nếu monthly bằng 0, số dư không thay đổi sau mỗi lần gọi:

```python
months_to_goal(balance + monthly, goal, monthly)
```

Nếu monthly âm, số dư còn giảm dần.

Vì vậy, lời gọi đệ quy không thể tiến đến điều kiện cơ sở.

**Cách sửa:** Kiểm tra monthly trước khi bắt đầu tính toán:

```python
if monthly <= 0:
    return None
```

Điều kiện này nên đặt sau điều kiện kiểm tra số dư đã đủ mục tiêu.

## 4. Phân tích lỗi RecursionError với mục tiêu 100 triệu

Dữ liệu:

- Mục tiêu: 100.000.000đ
- Số dư ban đầu: 0đ
- Tiền góp: 50.000đ/tháng

Số tháng cần thiết:

```text
100.000.000 / 50.000 = 2.000 tháng
```

Hàm đệ quy cần khoảng 2.001 khung gọi, bao gồm cả lời gọi ở điều kiện cơ sở.

Python mặc định giới hạn độ sâu đệ quy khoảng 1.000 tầng.

Do đó, chương trình vẫn gặp lỗi `RecursionError` dù đã sửa các lỗi logic.

## 5. Viết lại bằng vòng lặp

Sử dụng vòng lặp `while` để tính số tháng:

```python
def months_to_goal(balance, goal, monthly):
    if balance >= goal:
        return 0

    if monthly <= 0:
        return None

    months = 0

    while balance < goal:
        balance += monthly
        months += 1

    return months
```

**So sánh bộ nhớ phụ:**

| Phương pháp | Bộ nhớ phụ | Đặc điểm |
|---|---|---|
| Đệ quy | O(n) | Mỗi lần gọi tạo một khung trên call stack |
| Vòng lặp | O(1) | Chỉ sử dụng một số biến đếm cố định |

Với n là số tháng cần thiết, vòng lặp tiết kiệm bộ nhớ hơn và không bị giới hạn độ sâu đệ quy.

## 6. Vì sao không nên dùng sys.setrecursionlimit(100000)?

Không nên tăng giới hạn đệ quy lên 100.000 vì:

- Làm tăng lượng bộ nhớ sử dụng cho call stack.
- Có thể gây tràn stack và làm chương trình bị lỗi nghiêm trọng.
- Không giải quyết được vấn đề thiết kế thuật toán.
- Vòng lặp phù hợp hơn khi cần xử lý hàng nghìn hoặc hàng chục nghìn tháng.

Vì vậy, nên sử dụng vòng lặp thay vì tăng giới hạn đệ quy.

## 7. Bốn bộ dữ liệu kiểm thử bổ sung

| STT | Số dư | Mục tiêu | Góp mỗi tháng | Kết quả mong đợi |
|---|---:|---:|---:|---|
| 1 | 6.000.000 | 5.000.000 | 100.000 | 0 tháng |
| 2 | 0 | 1.000.000 | 300.000 | 4 tháng |
| 3 | 1.000.000 | 5.000.000 | 0 | None |
| 4 | 0 | 20.000 | 1 | 20.000 tháng |

## 8. Kết luận

Chương trình ban đầu có ba lỗi chính:

1. Thiếu `return` ở bước đệ quy gây lỗi `TypeError`.
2. Điều kiện cơ sở sử dụng `==` thay vì `>=`, khiến chương trình không dừng khi góp vượt mục tiêu.
3. Không kiểm tra mức góp nhỏ hơn hoặc bằng 0, khiến đệ quy không tiến đến điều kiện dừng.

Sau khi sửa lỗi và chuyển sang vòng lặp, chương trình có thể xử lý mục tiêu hàng chục nghìn tháng với bộ nhớ phụ O(1), tránh được lỗi `RecursionError`.