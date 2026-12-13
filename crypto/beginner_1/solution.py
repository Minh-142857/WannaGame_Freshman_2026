def XOR(a, b):
    return bytes([x ^ y for x, y in zip(a, b)])

f = bytes.fromhex("30271c2f2321c0a06bfeb8f64df0ca072b048fe963e8fe6ebef261")
g = bytes.fromhex("e22d18f0944acef036f8554431459300fd24c2d9512c7a6908d3bc")
e = bytes.fromhex("853b7fade802600f05369fed11866d69a57f1f5971afd668fa4da0")

print(XOR(XOR(f, g), e)) # Output: b'W1{r_in_X0r_m34ns_RiCkRoLl}'
