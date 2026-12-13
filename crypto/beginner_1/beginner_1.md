# BEGINNER 1

**Category:** Crypto

**Author:** R1muru

**Người viết writeup:** Nguyễn Vũ Quang Minh (Minh-142857)

# TÓM TẮT ĐỀ BÀI

Tìm flag trong mã nguồn sau:

```py
import os

def XOR(a, b):
    return bytes([x ^ y for x, y in zip(a, b)])

FLAG = b"W1{????????????????????????}"

n = len(FLAG)
b = os.urandom(n)
d = os.urandom(n)
e = os.urandom(n)

a = XOR(FLAG, b)
c = XOR(d, e)
f = XOR(a, c)
g = XOR(b, d)

with open("output.txt", "w") as out:
    out.write(f"f = {f.hex()}\n")
    out.write(f"g = {g.hex()}\n")
    out.write(f"e = {e.hex()}\n")
```

Output:

```
f = 30271c2f2321c0a06bfeb8f64df0ca072b048fe963e8fe6ebef261
g = e22d18f0944acef036f8554431459300fd24c2d9512c7a6908d3bc
e = 853b7fade802600f05369fed11866d69a57f1f5971afd668fa4da0
```

# KIẾN THỨC CẦN CÓ

Phép toán XOR

# LỜI GIẢI

Phàn xạ đầu tiên của người mới luôn là cố gắng tìm `b`, `d`, `e`. Nhưng muốn tìm 3 chuỗi đó thì ta phải biết `n`, dẫn đến phải tìm độ dài `flag`, nhưng nó sẽ dẫn tới 2 vấn đề:

1. Làm sao ta biết `flag` thật sự dài bao nhiêu?
2. Giả sử ta dùng ma thuật của Nguyễn-san ở 2 bài Bus Stop (jk :penguin:) để tìm đc độ dài `flag`, thì ta vẫn phải dò từng chuỗi có thể để tìm. Tin vui là ta chắc chắn tìm được, còn tin buồn là không thể tìm kịp trong 8h của contest 🥀

Vậy có manh mối nào để ta tìm nhanh hơn không? Câu trả lời là có, cụ thể là dựa vào tính chất của phép XOR (`^`).

**NHẮC LẠI:** Một số tính chất của phép XOR:

```
1. Giao hoán: a ^ b = b ^ a.
2. Kết hợp: (a ^ b) ^ c = a ^ (b ^ c).
3. Có thể đảo ngược: a ^ b = c --> a = c ^ b.
4. a ^ 0 = a; a ^ a = 0.
```

Ta có thể thấy trong mã nguồn, chuỗi `f` và `g` phụ thuộc vào `a`, `b`, `c`, `d`, mà `a` với `c` thì tiếp tục phụ thuộc vào `FLAG`, `b`, `d`, `e`. Ta đã có `f`, `g` và `e`, vậy chỉ cần triệt tiêu những cái ta chưa biết là sẽ tìm được `FLAG`.

Lấy `f ^ g` (với mục tiêu gom `a`, `b`, `c`, `d` và triệt tiêu), ta có:

```
f ^ g = a ^ c ^ b ^ d
      = FLAG ^ b ^ d ^ e ^ b ^ d
      = FLAG ^ e (b và d đã bị triệt tiêu nhờ tính chất số 4)
```

Sử dụng tính chất đảo ngược, ta có `FLAG = f ^ g ^ e`. Tất cả đều có sẵn. **NHIỆM VỤ HOÀN THÀNH.**

Script giải mã:

```python
def XOR(a, b):
    return bytes([x ^ y for x, y in zip(a, b)])

f = bytes.fromhex("30271c2f2321c0a06bfeb8f64df0ca072b048fe963e8fe6ebef261")
g = bytes.fromhex("e22d18f0944acef036f8554431459300fd24c2d9512c7a6908d3bc")
e = bytes.fromhex("853b7fade802600f05369fed11866d69a57f1f5971afd668fa4da0")

print(XOR(XOR(f, g), e)) # Output: b'W1{r_in_X0r_m34ns_RiCkRoLl}'
```

# FLAG

```
W1{r_in_X0r_m34ns_RiCkRoLl}
```

# TRIVIA

```
To be updated...
```