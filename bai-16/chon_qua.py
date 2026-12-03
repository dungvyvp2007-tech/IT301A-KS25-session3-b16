from functools import lru_cache


def _is_valid_int(value: object) -> bool:
    """Kiểm tra giá trị là số nguyên thực sự (loại trừ bool)."""
    return isinstance(value, int) and not isinstance(value, bool)


@lru_cache(maxsize=None)
def _choose_cached(n: int, k: int) -> int:
    """Đệ quy có nhớ tính số cách chọn k phần tử từ n phần tử (0 <= k <= n)."""
    if k == 0 or k == n:
        return 1
    k = min(k, n - k)
    if k == 0:
        return 1
    return _choose_cached(n - 1, k - 1) + _choose_cached(n - 1, k)


def choose_count_v1(n: int, k: int) -> int:
    """Tính số cách chọn k hộp trong n hộp bằng đệ quy có nhớ (@lru_cache).

    Ý tưởng: Dùng công thức C(n, k) = C(n - 1, k - 1) + C(n - 1, k) kết hợp
    đối xứng C(n, k) = C(n, n - k) và bộ nhớ đệm để tránh tính lặp lại.
    Độ phức tạp: Thời gian O(n * min(k, n - k)), bộ nhớ phụ O(n * min(k, n - k))
    kể cả call stack.
    """
    if not (_is_valid_int(n) and _is_valid_int(k)):
        return 0
    if n <= 0 or k < 0 or k > n:
        return 0
    if k == 0 or k == n:
        return 1
    return _choose_cached(n, min(k, n - k))


def choose_count_v2(n: int, k: int) -> int:
    """Tính số cách chọn k hộp trong n hộp bằng quy hoạch động mảng 1D.

    Ý tưởng: Duy trì mảng dp kích thước k + 1 (với k được rút gọn về
    min(k, n - k)) và cập nhật ngược từ phải sang trái qua từng bước 1..n
    theo quy tắc tam giác Pascal, không dùng đệ quy.
    Độ phức tạp: Thời gian O(n * min(k, n - k)), bộ nhớ phụ O(min(k, n - k)).
    """
    if not (_is_valid_int(n) and _is_valid_int(k)):
        return 0
    if n <= 0 or k < 0 or k > n:
        return 0
    if k == 0 or k == n:
        return 1

    k = min(k, n - k)
    dp = [0] * (k + 1)
    dp[0] = 1

    for i in range(1, n + 1):
        upper = i if i < k else k
        for j in range(upper, 0, -1):
            dp[j] += dp[j - 1]

    return dp[k]


def prize_message(n: int, k: int) -> str:
    """Trả về thông báo kết quả số cách chọn hộp theo nghiệp vụ trò chơi."""
    if not (_is_valid_int(n) and _is_valid_int(k)):
        return "Dữ liệu trò chơi không hợp lệ."
    if n <= 0 or k <= 0:
        return "Dữ liệu trò chơi không hợp lệ."
    if k > n:
        return f"Không đủ ô: cần chọn {k} ô nhưng chỉ có {n} ô."

    ways = choose_count_v2(n, k)
    return f"Có {ways} cách chọn {k} ô trong {n} ô."


if __name__ == "__main__":
    sample_cases = [
        (5, 2),
        (10, 10),
        (4, 6),
        (0, 2),
        (40, 20),
        (60, 30),
    ]
    for boxes, picks in sample_cases:
        print(prize_message(boxes, picks))