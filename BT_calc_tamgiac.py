""" Chuong trinh xac dinh 3 diem tao thanh tam giac hay khong.
Neu co thi la tam giac gi (thuong, deu, vuong, can)?
Sau do thi tinh chu vi va dien tich tam giac """

import math

print("Chuong trinh tam giac")

print("Nhap toa do diem A: ")
xA = float(input("Nhap toa do x: "))
yA = float(input("Nhap toa do y: "))
zA = float(input("Nhap toa do z: "))

print("Nhap toa do diem B: ")
xB = float(input("Nhap toa do x: "))
yB = float(input("Nhap toa do y: "))
zB = float(input("Nhap toa do z: "))

print("Nhap toa do diem C: ")
xC = float(input("Nhap toa do x: "))
yC = float(input("Nhap toa do y: "))
zC = float(input("Nhap toa do z: "))

AB = math.sqrt((xB-xA)**2 + (yB-yA)**2 + (zB-zA)**2)
BC = math.sqrt((xC-xB)**2 + (yC-yB)**2 + (zC-zB)**2)
AC = math.sqrt((xC-xA)**2 + (yC-yA)**2 + (zC-zA)**2)

print(f"AB = {AB}")
print(f"BC = {BC}")
print(f"AC = {AC}")

# Kiem tra tam giac
# Luu y: dung ham isclose de so sanh 2 so thuc, vi so thuc co the khac nhau rat nho do sai so lam tron cua may tinh
if (AB + BC > AC) and (AB + AC > BC) and (BC + AC > AB):
    print("3 diem tao thanh tam giac")
    # Xac dinh loai tam giac
    if (math.isclose(AB, BC) and math.isclose(BC, AC)):
        print("Day la tam giac deu")
    elif (math.isclose(AB, BC) or math.isclose(AB, AC) or math.isclose(BC, AC)):
        if math.isclose(AB**2 + BC**2, AC**2) or math.isclose(AB**2 + AC**2, BC**2) or math.isclose(BC**2 + AC**2, AB**2):
            print("Day la tam giac vuong can")
        else:
            print("Day la tam giac can")
    elif(math.isclose(AB**2 + BC**2, AC**2) or math.isclose(AB**2 + AC**2, BC**2) or math.isclose(BC**2 + AC**2, AB**2)):
        print("Day la tam giac vuong")
    else:
        print("Day la tam giac thuong")
    P = AB + BC + AC
    print(f"Chu vi tam giac = {P}")
    # Tinh dien tich tam giac
    p = P / 2
    S = math.sqrt(p * (p - AB) * (p - BC) * (p - AC))
    print(f"Dien tich tam giac = {S:.4f}")
else:
    print("3 diem khong tao thanh tam giac")

    
