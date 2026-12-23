""" Su dung vong while co ban: Yeu cau nguoi dung nhap vao mot con so n>0. 
Neu nhap sai thi yeu cau nguòi dung nhap lai """

n = -1

while (n<=0):
    n = int(input("Nhap vao n (n>0): "))
print(f"So ban vua nhap la: {n}")

i=1
tong=0
while (i<=n):
    tong += i
    i += 1
print(f"Tong tu 1 den {n} la: {tong}")

# Vong lap while ket hop voi else
j=0
while (j<=10):
    print(f"{j}. Ben trong vong lap")
    j += 1
else:
    print(f"{j}. Ben ngoai vong lap")

# Vong lap while-else ket hop voi break
# break se lam cho else khong duoc thuc hien, thoat han ra khoi while-else
j=0
while j <= 10:
    print(f"{j}. Ben trong vong lap")
    j += 1
    if (j == 5): 
        break
else:
    print(f"{j}. Ben ngoai vong lap")







