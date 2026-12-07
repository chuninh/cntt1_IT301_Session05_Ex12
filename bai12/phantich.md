
1. Input / Output

| Hàm                          | Đầu vào                           | Kết quả trả về          |
|------------------------------|-----------------------------------|-------------------------|
| `remove_cancelled(orders)`   | List các tuple `(mã, trạng thái)` | Số đơn hủy đã xóa       |
| `keep_last(orders, k)`       | List và số nguyên `k`             | Số đơn cũ đã bỏ         |
| `cleanup_message(orders, k)` | List và số nguyên `k`             | Chuỗi thông báo kết quả |

Các trường hợp đặc biệt:

- Không có đơn hủy: trả 0, list không đổi.
- Tất cả đơn bị hủy: trả số đơn ban đầu, list rỗng.
- k >= len(orders): giữ nguyên list, trả 0.
- k <= 0: xóa toàn bộ list, trả số phần tử ban đầu.
- Các hàm đều sửa list tại chỗ, không tạo list mới.

2. Bản cũ: vì sao bỏ sót, số tham chiếu phải dịch

Code cũ:

```python
for order in orders:
    if is_cancelled(order[1]):
        orders.remove(order)
```

Khi xóa GF2, GF3 được dịch sang vị trí của GF2. Bộ lặp tiếp tục tăng chỉ số nên bỏ qua GF3 dù GF3 cũng bị hủy.

Với dữ liệu 7 đơn mẫu:

- Xóa GF2: 5 phần tử phía sau phải dịch.
- Xóa GF6: 1 phần tử phía sau phải dịch.
- Tổng cộng: 6 lần dịch chuyển.

Ngoài ra, remove() phải tìm phần tử từ đầu list nên xử lý nhiều đơn hủy sẽ rất chậm.

3. Cách dọn một lượt; chạy tay ví dụ

Sử dụng hai chỉ số:

- read_index: đọc từng phần tử.
- write_index: ghi đơn hợp lệ vào vị trí tiếp theo.

Nếu đơn không bị hủy, ghi vào orders[write_index] rồi tăng chỉ số ghi. Nếu đơn bị hủy, bỏ qua.

Cuối cùng dùng:

```python
del orders[write_index:]
```

Kết quả: [GF1, GF4, GF5, GF7], xóa được 3 đơn hủy.

4. keep_last có ghi đè không?

Không. Với n phần tử và cần giữ k phần tử cuối:

```python
start_index = n - k
```

Dời lần lượt:

```python
for offset in range(k):
    orders[offset] = orders[start_index + offset]
```

Vì start_index > 0 khi 0 < k < n, vị trí đích luôn nhỏ hơn vị trí nguồn. Do đó không ghi đè phần tử nguồn chưa được đọc.

Sau đó xóa đuôi:

```python
del orders[k:]
```

Ví dụ [A, B, C, D, E], giữ 2 phần tử cuối sẽ được [D, E].

Nếu k >= n, giữ nguyên; nếu k <= 0, xóa toàn bộ.

Về sửa tại chỗ: Không dùng:

```python
orders = [o for o in orders if not is_cancelled(o[1])]
```

Vì cách này tạo list mới, khiến same is orders trả về False. Dùng ghi đè và del giữ nguyên đối tượng list nên same is orders trả về True.

Chi phí xóa đuôi:del orders[index:] tối đa O(n), không làm thay đổi Big-O tổng thể vì thuật toán vốn đã O(n).

5. Bộ dữ liệu thử

| Dữ liệu                    | Kết quả mong đợi                 | Kết quả chạy thật |
|----------------------------|----------------------------------|-------------------|
| 7 đơn mẫu                  | Xóa 3, còn GF1, GF4, GF5, GF7    | Xóa 3, còn GF1, GF4, GF5, GF7   
| [A-DONE]                   | Xóa 0, giữ nguyên                | 
| [A-CANCELLED, B-cancelled] | Xóa 2, list rỗng                 |
| [1,2,3], k=5               | Bỏ 0, giữ nguyên                 |     
| [1,2,3], k=1               | Bỏ 2, còn [3]                    | 
| [1,2,3], k=0               | Bỏ 3, list rỗng                  | 
| 200.000 đơn, k=1000        | Xóa 66.667, bỏ 132.333, còn 1.000| Xóa 66.667, bỏ 132.333, còn 1.000; đơn đầu GF198500 

6. Độ phức tạp

| Cách                   | Thời gian | Bộ nhớ phụ |
|------------------------|-----------|------------|
| Bản cũ dùng `remove()` | O(n²)     | O(1)       |
| `remove_cancelled`     | O(n)      | O(1)       |
| `keep_last`            | O(n)      | O(1)       |

- Bản cũ chậm vì phải tìm kiếm và dịch chuyển nhiều lần.
- remove_cancelled chỉ duyệt list một lượt.
- keep_last dời các phần tử cần giữ rồi xóa phần đuôi.
- cleanup_message gọi hai hàm trên nên có độ phức tạp O(n).
