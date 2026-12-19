# LÀNG XÌ MI

**Category:** Crypto

**Author:** VuiVe

**Người viết writeup:** Nguyễn Vũ Quang Minh (Minh-142857)

**Advisor:** VuiVe, KranBoring

# TÓM TẮT ĐỀ BÀI

```
Các tí đã tìm ra cách liên lạc mới mà lão gà khô không thể hiểu dù có nghe toàn bộ cuộc trò chuyện. Lão gà khô đã ra lệnh cho bạn dịch thứ ngôn ngữ kì lạ này và cho hắn biết Tí vua đã nói gì với cả làng !!!!
```

Mã nguồn:

```py
from Crypto.Util.number import *
from sympy import nextprime
from SECRET import flag

p = getPrime(2048)
q = nextprime(nextprime(p))

a = getPrime(2048)
b = nextprime(nextprime(a))

n = p * a
m = q * b

c1 = pow(flag, 65537, n)
c2 = pow(flag, 65537, m)

print("n =", n)
print("m =", m)
print("c1 =", c1)
print("c2 =", c2)

# Output đầy đủ trong file chall.py
# n = ...
# m = ...
# c1 = ...
# c2 = ...
```

# KIẾN THỨC CẦN CÓ

Fermat Attack, RSA

# CƠ SỞ LÝ THUYẾT

Để có thể hiểu được lời giải, ta có thể tìm hiểu về các kiến thức sau:

1. Cách hoạt động của mã hóa RSA: [**Nguồn tham khảo:** (Undergraduate texts in mathematics) Jeffrey Hoffstein, Jill Pipher, J.H. Silverman - An introduction to mathematical cryptography-Springer (2008)]

![Cách hoạt động của mã hóa RSA](image/theory.PNG)

2. Fermat Attack: [Link](https://www.google.com/goto?url=CAEScAHEIkXXD07Le6Eit_hRviPJwejfHEpEgrkzSAjdDsjCOEDma8GyaXvJPKHcQk9_6-FpLBDsryqpfXzTUoWr-LkYFxmeWiyKoM7awrdL91zuL-22LK79hfSoxAREHmoUatlzK_nlTtWQcNWsP8IInPk)

- **LƯU Ý:** Fermat Attack **không trực tiếp giải ra `p` và `q`**. Nó chỉ tìm `x`, `y` thỏa mãn $N = x^2 - y^2$, từ đó ta mới tính `p = x + y` và `q = x - y` (hầu hết code đều kết hợp bước giải hệ để thuận tiện hơn).

# LỜI GIẢI

Từ mã nguồn ta có cấu trúc hoạt động của chương trình như sau:

```
1. Chọn ngẫu nhiên 2 số nguyên tố p, a 2048-bit, sau đó lấy q, b lần lượt là 2 số nguyên tố nhỏ thứ hai lớn hơn p và a.
2. Tính n = p * a, m = q * b.
3. Lấy e = 65537, tính c1 = flag^e (mod n), c2 = flag^e (mod m) (flag ở đây là 1 số).
```

Trong contest đã có 1 hint như sau:

![Hint bài toán](image/hint.PNG)

Từ mã nguồn ta có thể nhận ra pattern của RSA, và khi search trên Google 2 từ khóa trên, ta sẽ được đưa tới Fermat Attack - 1 dạng phân tích 2 thừa số nguyên tố gần nhau ($|p - q| \le N^{\frac{1}{4}}$). Chi tiết bạn đọc có thể xem lại trên phần Cơ sở lý thuyết.

Câu hỏi bây giờ chỉ còn là: Ta đã có code Fermat Attack (copy paste từ Internet :penguin:), nhưng ta sẽ bỏ số nào vào?

Ta đã biết `p`, `q` và `a`, `b` là 2 cặp số nguyên tố gần nhau. Thử nghiệm Fermat Attack trên `n * m`:

![Kết quả chạy Fermat trên n * m](image/fermat_test.PNG)

Nhưng giải Fermat ra không đồng nghĩa với việc nó chắc chắn đúng. Tiếp tục thử GCD và kiểm tra 2 thứ:

1. `p`, `q`, `a`, `b` có phải số nguyên tố không? (Ta có thể lấy thêm `GCD(n1, m)` và `GCD(m1, n)` để kiểm chứng thêm)

```python
from Crypto.Util.number import isPrime, GCD

...

n1, m1 = fermat(n * m)
p, q = GCD(n1, n), GCD(m1, m)
a, b = n // p, m // q

print(p)
print(q)
print(a)
print(b)
print(isPrime(p))
print(isPrime(q))
print(isPrime(a))
print(isPrime(b))
```

![Kết quả kiểm chứng p, q, a, b có phải số nguyên tố không](image/check_prime.PNG)

2. `n` có bằng `p * a`, m có bằng `q * b` không?

```python
print(n - p * a)
print(m - q * b)
```

![Kết quả kiểm chứng tích có bằng n, m không](image/check_equal.PNG)

Như vậy ta thấy `p`, `q`, `a`, `b` là các số nguyên tố thỏa mãn. Công việc cuối cùng là giải RSA, sau đó đổi kết quả ra `bytes` để lấy flag.

**LƯU Ý:** Toàn bộ cách giải trên đều chỉ mang tính thực nghiệm. Cách này chỉ đúng trên trường hợp có sẵn trong file đề bài, không đảm bảo tính đúng đắn trong mọi trường hợp.

Script giải mã:

```python
from Crypto.Util.number import long_to_bytes, GCD
import gmpy2

def fermat(n):
    a = gmpy2.isqrt(n)
    check = n - a * a
    b = gmpy2.isqrt(check)
    while b * b != check:
        a = a + 1
        check = a * a - n
        b = gmpy2.isqrt(check)
    p = a + b
    q = a - b
    return p, q

n = ...
m = ...
c1 = ...
c2 = ...
e = 65537
    
n1, m1 = fermat(n * m)
p, q = GCD(n1, n), GCD(m1, m)
a, b = n // p, m // q

d = pow(e, -1, (p - 1) * (a - 1))
print(long_to_bytes(pow(c1, d, n))) # Output: b'W1{hay_can_than_lao_ga_kho}'
```

# FLAG

```
W1{hay_can_than_lao_ga_kho}
```

# TRIVIA

```
To be updated...
```