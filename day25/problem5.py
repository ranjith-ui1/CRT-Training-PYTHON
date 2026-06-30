n = int(input())

bits = bin(n)[2:]
toggled = ''.join('1' if b == '0' else '0' for b in bits)

print(int(toggled, 2))