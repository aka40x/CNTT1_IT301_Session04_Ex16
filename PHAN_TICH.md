# Phân tích và thiết kế: số cách chọn hộp quà

## 1. Input / Output

| Hàm | Đầu vào (kiểu dữ liệu) | Trả về khi hợp lệ | Trả về trong các bẫy |
|---|---|---|---|
| `choose_count_v1(n, k)` | `n: int`, `k: int` | `int`, ví dụ `(5, 2)` → `10` | `k = 0` hoặc `k = n` → `1`; `k < 0` hoặc `k > n` → `0`; kết quả lớn vẫn là `int` chính xác |
| `choose_count_v2(n, k)` | `n: int`, `k: int` | Giống v1 | Giống v1 |
| `prize_message(n, k)` | `n: int`, `k: int` | `"Có 10 cách chọn 2 ô trong 5 ô."` | `n <= 0` hoặc `k <= 0` → `"Dữ liệu trò chơi không hợp lệ."`; `k > n` → `"Không đủ ô: cần chọn k ô nhưng chỉ có n ô."`; bản đồ 40 và 300 ô trả lời trong 2 giây |

## 2. Giải pháp 1: đệ quy có ghi nhớ

Ý tưởng: xét ô cuối cùng, hoặc chọn nó, hoặc không chọn, rồi cộng hai số cách. Mỗi bài toán con `(n, k)` được lưu bằng `lru_cache` nên chỉ tính một lần.

Minh họa: 5 ô chọn 2 = (4 ô chọn 1) + (4 ô chọn 2) = 4 + 6 = 10.

Mã giả:

```
C(n, k):
    nếu k < 0 hoặc k > n: trả về 0
    nếu k = 0 hoặc k = n: trả về 1
    nếu (n, k) đã lưu: trả về giá trị đã lưu
    lưu và trả về C(n-1, k-1) + C(n-1, k)
```

Ba câu hỏi kiểm tra:

- Cơ sở: `k = 0` hoặc `k = n` → 1 (`k` ngoài khoảng → 0).
- Phần ghép: `C(n-1, k-1) + C(n-1, k)`.
- Tiến về cơ sở: mỗi lần gọi `n` giảm 1, nên sẽ gặp `k = 0` hoặc `k = n`.

Độ sâu call stack lớn nhất: `n` tầng khi `0 < k < n` (5 ô chọn 2: 5 tầng; 300 ô: 300 tầng).

## 3. Giải pháp 2: nhân dồn bằng số nguyên (vòng lặp)

Ý tưởng: đặt `m = n - k`, đi từ `C(m, 0) = 1` lên `C(m+k, k)` bằng công thức `C(m+i, i) = C(m+i-1, i-1) * (m+i) / i`. Sau mỗi bước kết quả là một số tổ hợp nên phép chia nguyên không có dư. Dùng `C(n, k) = C(n, n-k)` để lặp ít hơn.

Minh họa: 5 ô chọn 2: `1 * 4 // 1 = 4`, rồi `4 * 5 // 2 = 10`.

Mã giả:

```
C(n, k):
    nếu k < 0 hoặc k > n: trả về 0
    k = min(k, n - k)
    kết quả = 1
    với i từ 1 đến k:
        kết quả = kết quả * (n - k + i) chia nguyên cho i
    trả về kết quả
```

Không phải đệ quy. Call stack chỉ có 1 tầng.

## 4. Đo thời gian và số lời gọi

Thời gian là mỗi lần gọi, lấy giá trị nhỏ nhất của 7 lượt `timeit`. Với GP1, cache được xóa trước mỗi lần gọi.

| Kích thước | Giải pháp 1 (giây) | Giải pháp 2 (giây) | Số lời gọi GP1 | Số lời gọi GP2 |
|---|---|---|---|---|
| n=16, k=8 | 1.06e-05 | 3.6e-07 | 129 (80 miss, 49 hit) | 1 |
| n=18, k=9 | 1.35e-05 | 4.2e-07 | 163 (99 miss, 64 hit) | 1 |
| n=20, k=10 | 1.67e-05 | 4.6e-07 | 201 (120 miss, 81 hit) | 1 |
| n=22, k=11 | 2.02e-05 | 4.9e-07 | 243 (143 miss, 100 hit) | 1 |
| n=300, k=150 | 5.3e-03 | 1.1e-05 | 45001 (22800 miss, 22201 hit) | 1 |

Tham khảo, đệ quy **không** ghi nhớ (cách ban đầu của nhóm):

| n | 16 | 18 | 20 | 22 |
|---|---|---|---|---|
| Thời gian (giây) | 1.5e-03 | 5.7e-03 | 2.2e-02 | 8.3e-02 |
| Số lời gọi | 25739 | 97239 | 369511 | 1410863 |

Số lời gọi bằng `2*C(n, k) - 1`, tăng gần 4 lần mỗi khi n thêm 2. Vì vậy 40 ô chọn 20 cần khoảng 2.8e11 lời gọi và màn hình đứng yên.

Phiên bản Python và máy đo: Python 3.13.18, Linux 6.18, máy ảo đám mây 2 nhân Intel Xeon, RAM 7.8 GiB.

## 5. So sánh

| Tiêu chí | Giải pháp 1 | Giải pháp 2 |
|---|---|---|
| Thời gian (Big-O) | O(k(n-k)) | O(min(k, n-k)) |
| Bộ nhớ phụ, kể cả call stack (Big-O) | O(k(n-k)) cache + O(n) stack | O(1) biến |
| Kết quả đo | 300 ô: 5.3e-03 giây | 300 ô: 1.1e-05 giây |
| Dễ đọc, dễ bảo trì | Sát với cách nghĩ "chọn hoặc không chọn" | Ngắn, nhưng cần chú thích vì sao chia hết |
| Phù hợp với bối cảnh | Đạt 2 giây; n cỡ hàng nghìn có thể `RecursionError`, cache giữ bộ nhớ | Đạt 2 giây; không đệ quy, hợp với thiết bị yếu |

Big-O ở trên coi mỗi phép tính số nguyên là O(1).

Giải pháp được chọn và lý do: **giải pháp 2**. Ở 300 ô nó nhanh hơn giải pháp 1 hàng trăm lần theo số đo, chỉ dùng vài biến, và không có nguy cơ `RecursionError` khi bản đồ lớn hơn.

## 6. Chạy tay (5 ô chọn 2)

Giải pháp 1, cây lời gọi (`*` là bài toán con gặp lại, lấy từ cache):

```
C(5,2) = 10
├── C(4,1) = 4
│   ├── C(3,0) = 1
│   └── C(3,1) = 3
│       ├── C(2,0) = 1
│       └── C(2,1) = 2
│           ├── C(1,0) = 1
│           └── C(1,1) = 1
└── C(4,2) = 6
    ├── C(3,1) = 3  *
    └── C(3,2) = 3
        ├── C(2,1) = 2  *
        └── C(2,2) = 1
```

Giải pháp 2, bảng giá trị:

| Bước | Giải pháp 2 |
|---|---|
| Khởi tạo | `k = min(2, 3) = 2`, kết quả = 1 |
| i = 1 | `1 * 4 // 1 = 4` |
| i = 2 | `4 * 5 // 2 = 10` |

Bài toán con bị tính lặp lại; tổng số lời gọi:

- GP1: `C(3,1)` và `C(2,1)` được gọi lại. Tổng 13 lời gọi: 11 bài toán con được tính, 2 lần lấy từ cache. Nếu không ghi nhớ thì là 19 lời gọi.
- GP2: không có bài toán con lặp lại; 1 lời gọi, tính 2 giá trị.