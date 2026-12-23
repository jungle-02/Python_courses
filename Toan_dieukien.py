""" Su dung toan tu dieu kien (toan tu ba ngoi) """

# [tra ve khi dk dung] if [dieu kien] else [tra ve khi dk sai]

x = "DUNG" if (5>3) else "SAI"
print(x)

x = int(input("Nhap vao so nguyen: "))
kq = "chan" if (x%2==0) else "le"
print(f"So {x} la so {kq}")


