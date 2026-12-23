""" Chuong trinh giai phuong trinh bac nhat ax + b = 0 """

a = float(input("Nhap vao he so a: "))
b = float(input("Nhap vao he so b: "))

if (a == 0):
    if (b == 0):
        print("Phuong trinh co vo so nghiem")
    else:
        print("Phuong trinh vo nghiem")
else:
    print(f"Phuong trinh co nghiem la: {(-b/a):.2f}")             

