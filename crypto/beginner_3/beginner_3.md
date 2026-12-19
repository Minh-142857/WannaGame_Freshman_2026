# BEGINNER 3

**Category:** Crypto

**Author:** R1muru

**Người viết writeup:** Nguyễn Vũ Quang Minh (Minh-142857)

**Advisor:** VuiVe

# TÓM TẮT ĐỀ BÀI

Tìm flag trong mã nguồn sau:

```py
from Crypto.Util.number import getPrime, bytes_to_long, GCD

FLAG = b'W1{??????????????????}'

p = getPrime(512)
q = getPrime(512)
r = getPrime(512)

while r <= q:
    r = getPrime(512)

N1 = p * q
N2 = p * r

e1 = getPrime(20)
e2 = getPrime(20)
while GCD(e1, (p - 1) * (q - 1)) != 1:
    e1 = getPrime(20)
while GCD(e2, (p - 1) * (r - 1)) != 1:
    e2 = getPrime(20)

m = bytes_to_long(FLAG)
c = pow(pow(m, e1, N1), e2, N2)

print(f"N1 = {N1}")
print(f"N2 = {N2}")
print(f"e1 = {e1}")
print(f"e2 = {e2}")
print(f"c = {c}")
```

Output: Xem trong file output.txt (do quá dài)

# KIẾN THỨC CẦN CÓ

Đại số modulo, mã hóa RSA

# CƠ SỞ LÝ THUYẾT

Để có thể hiểu được lời giải, ta có thể tìm hiểu về cách hoạt động của mã hóa RSA ở dưới. Bạn đọc có thể tìm hiểu thêm ở nguồn tham khảo nếu quan tâm tới kiến thức trên.

**Nguồn tham khảo:** (Undergraduate texts in mathematics) Jeffrey Hoffstein, Jill Pipher, J.H. Silverman - An introduction to mathematical cryptography-Springer (2008)

![Cách hoạt động của mã hóa RSA](image/theory.PNG)

# LỜI GIẢI

Từ mã nguồn ta có cấu trúc hoạt động của chương trình như sau:

```
1. Chọn ngẫu nhiên 3 số nguyên tố p, q, r (r > q), và 2 số mũ e1, e2.
2. Tính N1 = p * q, N2 = p * r.
3. Chuyển đổi FLAG thành số nguyên, sau đó mã hóa 2 lớp RSA:
- Lớp 1: Mã hóa FLAG thành c0, sử dụng e1 và N1.
- Lớp 2: Mã hóa c0 thành c, sử dụng e2 và N2.
```

**Note:** Tại sao lại phải lấy $r > q$? Vì khi mã hóa 2 lớp, để giải mã nguyên vẹn $c_0$ mà không bị giảm modulo, ta bắt buộc phải chọn $N_2 > c_0$. Mà $0 \le c_0 < N_1$ nên $N_2 > N_1$, hay $r > q$.

Vì `N1` và `N2` đều dùng chung số nguyên tố `p`, ta dễ dàng tìm lại được `p`, `q`, `r` bằng `GCD` và phép chia cơ bản. Sau đó, ta có thể giải mã flag bằng thuật toán giải mã RSA đã được trình bày trên phần **Cơ sở lý thuyết**.

Script giải mã:

```python
from Crypto.Util.number import long_to_bytes, GCD

... # Lấy từ file output.txt

p = GCD(N1, N2)
q, r = N1 // p, N2 // p

d1, d2 = pow(e1, -1, (p - 1) * (q - 1)), pow(e2, -1, (p - 1) * (r - 1))
print(long_to_bytes(pow(pow(c, d2, N2), d1, N1))) # Output: b'W1{ch1ck3n_1s_d3lici0us_f8u34y7}'
```

# FLAG

```
W1{ch1ck3n_1s_d3lici0us_f8u34y7}
```

# TRIVIA

```
To be updated...
```