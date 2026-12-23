""" Chuong trinh giai phuong trinh bac 2 ax^2+bx+c=0 """

import math

print("Giai phuong trinh bac 2 ax^2+bx+c=0")

a = float(input("Nhap he so a: "))
b = float(input("Nhap he so b: "))
c = float(input("Nhap he so c: "))

if (a == 0):
    if (b == 0):
        if (c == 0):
            print("Phuong trinh co vo so nghiem")
        else:
            print("Phuong trinh vo nghiem")
    else:
        print(f"Phuong trinh co 1 nghiem la x = {-c/b:.4f}")
else:
    delta = b**2 - 4*a*c
    if (delta > 0):
        x1 = (-b - math.sqrt(delta)) / (2*a)
        x2 = (-b + math.sqrt(delta)) / (2*a)
        print(f"Phuong trinh co 2 nghiem phan biet: x1 = {x1:.4f}, x2 = {x2:.4f}")
    elif (delta == 0):
        x = -b / (2*a)
        print(f"Phuong trinh co nghiem kep: x1 = x2 = {x:.4f}")
    else:
        print("Phuong trinh vo nghiem")

    
