"""Đếm số cách chọn ô quà trong trò chơi "Mở hộp may mắn" của ví MoMo."""

# Tóm tắt phân tích (bản đầy đủ ở PHAN_TICH.md):
# - v1: đệ quy có ghi nhớ, thời gian O(k(n-k)), bộ nhớ O(k(n-k)).
# - v2: nhân dồn bằng số nguyên, O(min(k, n-k)) phép tính, bộ nhớ phụ O(1).
# - prize_message dùng v2: nhanh hơn, ít bộ nhớ, không lo RecursionError.


from functools import lru_cache


# Ý tưởng: xét ô cuối, hoặc chọn nó hoặc không; ghi nhớ bài toán con đã tính.
# Thời gian O(k(n-k)); bộ nhớ O(k(n-k)) cho cache, call stack sâu O(n).
@lru_cache(maxsize=None)
def choose_count_v1(n, k):
    """Số cách chọn k ô khác nhau trong n ô (không kể thứ tự); k < 0 hoặc k > n thì 0."""
    if k < 0 or k > n:
        return 0
    # Cơ sở: không chọn ô nào hoặc chọn hết
    if k == 0 or k == n:
        return 1
    # Phần ghép: có chọn ô cuối + không chọn ô cuối
    return choose_count_v1(n - 1, k - 1) + choose_count_v1(n - 1, k)


# Ý tưởng: C(m+i, i) = C(m+i-1, i-1) * (m+i) / i, với m = n - k; nhân dồn từ 1.
# Thời gian O(min(k, n-k)) phép tính; bộ nhớ phụ O(1) biến.
def choose_count_v2(n, k):
    """Cùng kết quả với choose_count_v1, cài theo giải pháp thứ hai."""
    if k < 0 or k > n:
        return 0
    k = min(k, n - k)  # C(n, k) = C(n, n-k)
    result = 1
    for i in range(1, k + 1):
        # Nhân trước, chia sau: phép chia luôn hết nên không cần số thực
        result = result * (n - k + i) // i
    return result


# Ý tưởng: kiểm tra dữ liệu rồi đếm bằng giải pháp 2. Thời gian như v2.
def prize_message(n, k):
    """Thông báo trên màn hình trò chơi, dùng giải pháp đã chọn."""
    if n <= 0 or k <= 0:
        return "Dữ liệu trò chơi không hợp lệ."
    if k > n:
        return f"Không đủ ô: cần chọn {k} ô nhưng chỉ có {n} ô."
    return f"Có {choose_count_v2(n, k)} cách chọn {k} ô trong {n} ô."


if __name__ == "__main__":
    print(prize_message(5, 2))
    print(prize_message(10, 10))
    print(prize_message(4, 6))
    print(prize_message(0, 1))
    print(prize_message(40, 20))
    print(prize_message(60, 30))