# BEGINNER 2

**Category:** Crypto

**Author:** R1muru

**Người viết writeup:** Nguyễn Vũ Quang Minh (Minh-142857)

# TÓM TẮT ĐỀ BÀI

Tìm flag trong mã nguồn sau:

```py
#!/usr/bin/env python3
from random import randint

a = 13545051726494176090
p = 16535112829756995787

FLAG = b'W1{????????????????????????}'


def enc(flag):
    ct = []
    pt = ''.join([bin(i)[2:].zfill(8) for i in flag])
    for b in pt:
        e = randint(1, p - 1)  # p - 1 avoids e = p where a^p == a
        n = pow(a, e, p)
        if b == '1':
            ct.append(n)
        else:
            n = -n % p
            ct.append(n)
    return ct


print(enc(FLAG))
```

Output: Xem trong file output.txt (do quá dài)

# KIẾN THỨC CẦN CÓ

Đại số modulo, ký hiệu Legendre

# CƠ SỞ LÝ THUYẾT

Để có thể hiểu được lời giải, ta có thể tìm hiểu định nghĩa và một số tính chất của ký hiệu Legendre ở dưới. Bạn đọc có thể tự chứng minh những tính chất này (hoặc nhờ AI giải thích :penguin:)

Bên cạnh đó, ta sẽ tính ký hiệu Legendre thông qua **Tiêu chuẩn Euler**: $\left(\frac{a}{p}\right) \equiv a^{\frac{p - 1}{2}} \pmod p$.

Code tính:

```python
def legendre(a, p):
    return pow(a, (p - 1) // 2, p)
```

**Nguồn tham khảo:** (Undergraduate texts in mathematics) Jeffrey Hoffstein, Jill Pipher, J.H. Silverman - An introduction to mathematical cryptography-Springer (2008)

![Định nghĩa và tính chất của ký hiệu Legendre](image/theory_1.PNG)

![Tính thuận nghịch bậc hai](image/theory_2.PNG)

# LỜI GIẢI

Từ mã nguồn ta có cấu trúc hoạt động của chương trình như sau:

```
1. Mã hóa FLAG thành xâu nhị phân s.
2. Với mỗi bit b trong s:
- Chọn ngẫu nhiên số mũ e và tính n = a^e mod p.
+ Nếu b = '1': Tương ứng với n trong output.
+ Nếu b = '0': Tương ứng với -n mod p, hay nói cách khác là p - n, trong output.
```

Khi `b` = `1`: $$n \equiv a^e \pmod{p} \Leftrightarrow \left(\frac{n}{p}\right) = \left(\frac{a^e}{p}\right) = \left(\frac{a}{p}\right)^e$$

Khi `b` = `0`: $$-n \equiv a^e \pmod{p} \Leftrightarrow \left(\frac{-n}{p}\right) = \left(\frac{a^e}{p}\right) = \left(\frac{a}{p}\right)^e$$

Mặt khác, dễ dàng chứng minh $p \equiv 3 \pmod 4$ (bằng cách dùng Python :penguin:), từ đó ta có $\left(\frac{-n}{p}\right) = \left(\frac{-1}{p}\right)\left(\frac{n}{p}\right) = -\left(\frac{n}{p}\right)$. Khi đó ta có $\left(\frac{n}{p}\right) = -\left(\frac{a}{p}\right)^e$.

Vì ta tính ký hiệu Legendre thông qua định lý Euler nên kết quả sẽ được lấy theo modulo `p`, do đó ta có thể viết lại thành $\left(\frac{n}{p}\right) = p - \left(\frac{a}{p}\right)^e$.

Như vậy, ta chỉ cần tính trước $\left(\frac{a}{p}\right)^e$, sau đó so sánh nó với $\left(\frac{n}{p}\right)$ và xây lại xâu nhị phân ban đầu.

Mặt khác, khi ta tính $\left(\frac{a}{p}\right)$:

```python
def legendre(a, p):
    return pow(a, (p - 1) // 2, p)

a = 13545051726494176090
p = 16535112829756995787 
print(legendre(a, p)) # Output: 1
```

Từ đây ta suy ra được $\left(\frac{a}{p}\right)^e = 1$. Khi đó:

- `b` = 1 khi $\left(\frac{n}{p}\right) = 1$.
- `b` = 0 khi $\left(\frac{n}{p}\right) = p - 1$.

Script giải mã:

```python
def legendre(a, p):
    return pow(a, (p - 1) // 2, p)

a = 13545051726494176090
p = 16535112829756995787 
output = ... # Lấy từ file output.txt
ans = ""

for x in output:
    if(legendre(x, p) == 1): ans += '1'
    else: ans += '0'

print(ans) # Output: 01010111...
```

Sau khi có dãy nhị phân hoàn chỉnh, ta có thể sử dụng các công cụ chuyển đổi trên internet hoặc bổ sung vào script giải mã để tìm ra flag. **NHIỆM VỤ HOÀN THÀNH.**

# FLAG

```
W1{g00d_b0y_1s_4l1v3}
```

# TRIVIA

- Đây là bài toán Adrien's Signs trên CryptoHack, bạn đọc có thể làm lại [ở đây](https://cryptohack.org/courses/modular/adrien/).
- To be updated...