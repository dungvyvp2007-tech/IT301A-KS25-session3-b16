1.1. Input / Output & xu ly 5 bay du lieu
- Input: n, k (so nguyen int; kiem tra kieu isinstance(..., int) va not isinstance(..., bool) de tranh True/False bi coi la 1/0).
- Quy tac cua choose_count_v1(n, k) va choose_count_v2(n, k):
  + n <= 0 hoac k < 0 hoac k > n: tra ve 0 (Bay 2, Bay 3).
  + k == 0 hoac k == n: tra ve 1 (Bay 1).
  + Truong hop thuong (0 < k < n): toi uu doi xung k = min(k, n - k), tra ve so nguyen lon (int) chinh xac, khong dung so thuc (float) (Bay 4).
- Quy tac cua prize_message(n, k):
  + Neu n <= 0 hoac k <= 0 (hoac khong phai int hop le): "Du lieu tro choi khong hop le." (Bay 3).
  + Neu k > n: "Khong du o: can chon {k} o nhung chi co {n} o." (Bay 2).
  + Nguoc lai (1 <= k <= n): "Co {c} cach chon {k} o trong {n} o." voi c = choose_count_v2(n, k) (Bay 1, 4, 5).

1.2. Hai giai phap dem so cach chon

Giai phap 1 (choose_count_v1): de quy co nho (@lru_cache) theo cong thuc Pascal
- Y tuong: Xet hop thu n: hoac chon no (bai toan con C(n - 1, k - 1)), hoac khong chon (bai toan con C(n - 1, k)). Dung @lru_cache(maxsize=None) de luu ket qua cac trang thai (n, k) da tinh, tranh no ham mu nhu de quy thuan va tranh tran RecursionError khi chay tu k nho hoac dung quy hoach dong/memoization gon. (Luu y: neu n = 300, k = 150 di thang xuong C(150, 0) do sau de quy toi da khoang 150, nam gon trong gioi han mac dinh 1000 cua Python).
- Vi du n = 5, k = 2: C(5, 2) = C(4, 1) + C(4, 2) = 4 + 6 = 10.
- Ma gia:
ham v1(n, k):
    neu n <= 0 hoac k < 0 hoac k > n: tra ve 0
    neu k == 0 hoac k == n: tra ve 1
    k = min(k, n - k)
    neu (n, k) da co trong cache: tra ve cache[(n, k)]
    cache[(n, k)] = v1(n - 1, k - 1) + v1(n - 1, k)
    tra ve cache[(n, k)]
- 3 cau hoi kiem tra de quy (Lesson 01):
  1. Bai toan co so (Base case) co dung khong? Co, dung khi k == 0, k == n, hoac k > n / n <= 0.
  2. Bai toan con co thu nho ve base case khong? Co, moi nhanh giam n di 1 (va giam k di 1 o nhanh chon).
  3. Cong thuc gop co dung ban chat khong? Co, moi tap con k phan tu cua tap n phan tu hoac chua phan tu cuoi (C(n-1, k-1)) hoac khong chua (C(n-1, k)), hai tap nay roi nhau.
- Do sau call stack lon nhat: Toi da O(min(k, n - k)) (voi n = 300, k = 150, do sau toi da <= 150).

Giai phap 2 (choose_count_v2): quy hoach dong 1D (cong thuc nhan don / tam giac Pascal 1D)
- Y tuong: Dung mang 1 chieu dp kich thuoc k + 1 (sau khi dat k = min(k, n - k)), khoi tao dp[0] = 1. Voi moi buoc i tu 1 den n, cap nhat nguoc tu min(i, k) ve 1: dp[j] = dp[j] + dp[j - 1]. Cach nay khong dung de quy va chi giu mot mang 1D.
- Vi du n = 5, k = 2: Sau cac vong lap i = 1..5, dp[2] dat gia tri 10.
- Ma gia:
ham v2(n, k):
    neu n <= 0 hoac k < 0 hoac k > n: tra ve 0
    neu k == 0 hoac k == n: tra ve 1
    k = min(k, n - k)
    dp = mang (k + 1) phan tu 0; dp[0] = 1
    voi i tu 1 den n:
        voi j tu min(i, k) giam dan ve 1:
            dp[j] = dp[j] + dp[j - 1]
    tra ve dp[k]

1.3. Do hieu nang (timeit) & dem loi goi
Khi dien bang so do thuc te vao PHAN_TICH.md, ban ghi ro phien ban Python (python --version) va may do (CPU, RAM, OS), dong thoi chay do cho n = 16, 18, 20, 22 voi k = n // 2 (8, 9, 10, 11):
- Voi v1: goi v1.cache_clear() truoc moi lan do, dung timeit.repeat (vi du repeat=5, number=1000), va ghi v1.cache_info() (so hits, misses, currsize).
- Voi v2: dung timeit.repeat tuong tu; vong lap long nhau chay khoang n*(n+1)/2 phep cong (voi n = 300, k = 150 chi khoang 33,825 phep cong int, chay trong vai mili-giay).

1.4. Bang so sanh 5 tieu chi
Tieu chi | choose_count_v1 (De quy + lru_cache) | choose_count_v2 (Quy hoach dong 1D)
1. Thoi gian (Big-O) | O(n * k) (voi k <= n/2, toi da O(n^2 / 4)) | O(n * k) (voi k <= n/2, toi da O(n^2 / 4))
2. Bo nho phu + call stack (Big-O) | O(n * k) cho cache + O(k) call stack | O(k) mang 1D, khong ton call stack
3. Ket qua do (timeit) | Nhanh nho cache, nhung co chi phi goi ham & quan ly cache | Rat nhanh va on dinh, it overhead goi ham
4. Do de doc, de bao tri | De doc vi sat cong thuc de quy goc cua bai toan | Gon, tuong minh, khong phu thuoc gioi han de quy
5. Muc phu hop boi canh bai | Phu hop, nhung ton bo nho cache hon va co call stack | Phu hop nhat cho ban do lon (300 chon 150) va thiet bi rut gon

1.5. Lua chon cho prize_message
Chon choose_count_v2 cho prize_message vi do phuc tap thoi gian tuong duong nhung bo nho chi O(k), khong dung call stack de quy (tranh nguy co cham gioi han de quy neu mo rong kich thuoc ban do tren thiet bi rut gon), va toc do thuc thi rat nhanh cho 300 chon 150 (hoan toan duoi 2 giay).

(2) Chay tay truong hop n = 5, k = 2

2.1. Voi v1 (De quy co nho (n, k) sau khi rut gon k = min(k, n - k))
Cac loi goi (bo qua nhanh co k > n hoac n == k tra ve 1 ngay):
- (5, 2) -> goi (4, 1) va (4, 2)
  - (4, 1) -> goi (3, 0) [= 1] va (3, 1)
    - (3, 1) -> goi (2, 0) [= 1] va (2, 1)
      - (2, 1) -> goi (1, 0) [= 1] va (1, 1) [= 1] => tra ve 2
    - => (3, 1) tra ve 3; (4, 1) tra ve 1 + 3 = 4
  - (4, 2) -> goi (3, 1) (da co trong cache = 3, hit lap lai) va (3, 2)
    - (3, 2) -> rut gon thanh (3, 1) (da co trong cache = 3, hit lap lai)
    - => (4, 2) tra ve 3 + 3 = 6
- Tong ket qua: 4 + 6 = 10.
- Bai toan con lap lai: Trang thai (3, 1) xuat hien o ca nhanh (4, 1) va (4, 2) (va (3, 2) doi xung voi (3, 1)). Neu khong co cache, cay de quy se tinh lai (3, 1) va cac nhanh con nhieu lan.

2.2. Voi v2 (Bang dp kich thuoc 3, chi so 0..2)
Khoi tao: dp = [1, 0, 0].
- Khoi tao: min(i, 2) = -- | Cap nhat nguoc j: -- | Trang thai dp: [1, 0, 0] | So o dp duoc cap nhat: 0
- i = 1: min(i, 2) = 1 | Cap nhat nguoc j: j = 1: dp[1] = 0 + 1 = 1 | Trang thai dp: [1, 1, 0] | So o dp duoc cap nhat: 1
- i = 2: min(i, 2) = 2 | Cap nhat nguoc j: j = 2: dp[2] = 0 + 1 = 1; j = 1: dp[1] = 1 + 1 = 2 | Trang thai dp: [1, 2, 1] | So o dp duoc cap nhat: 2
- i = 3: min(i, 2) = 2 | Cap nhat nguoc j: j = 2: dp[2] = 1 + 2 = 3; j = 1: dp[1] = 2 + 1 = 3 | Trang thai dp: [1, 3, 3] | So o dp duoc cap nhat: 2
- i = 4: min(i, 2) = 2 | Cap nhat nguoc j: j = 2: dp[2] = 3 + 3 = 6; j = 1: dp[1] = 3 + 1 = 4 | Trang thai dp: [1, 4, 6] | So o dp duoc cap nhat: 2
- i = 5: min(i, 2) = 2 | Cap nhat nguoc j: j = 2: dp[2] = 6 + 4 = 10; j = 1: dp[1] = 4 + 1 = 5 | Trang thai dp: [1, 5, 10] | So o dp duoc cap nhat: 2
- Tong so o duoc tinh/cap nhat: 1 + 2 + 2 + 2 + 2 = 9 lan cap nhat o (dp[2] cuoi cung bang 10). Moi o dp[j] o moi hang duoc ghi de tuan tu qua cac buoc i (tuong ung cac hang cua tam giac Pascal).