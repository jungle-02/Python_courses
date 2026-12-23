""" Cac phep toan so hoc co ban trong Python """

# default: Nhap tu ban phim -> str
a = input("Nhap so a = ")
print("Kieu du lieu cua a:", type(a))
a = float(a);
print("Kieu du lieu cua a sau khi chuyen doi:", type(a))

b = input("Nhap so b = ")
print("Kieu du lieu cua b:", type(b))
b = float(b);
print("Kieu du lieu cua b sau khi chuyen doi:", type(b))

print(f"{a} + {b} = {a + b}")
print(f"{a} - {b} = {a - b}")
print(f"{a} * {b} = {a * b}")
print(f"{a} / {b} = {a / b}")
print(f"{a} % {b} = {a % b}") # Chia lay phan du
print(f"{a} ** {b} = {a ** b}") # Luy thua
print(f"{a} // {b} = {a // b}") # Chia lay phan nguyen

