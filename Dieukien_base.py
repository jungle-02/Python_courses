""" Su dung cac lenh if, elif, else """

x = int(input("Nhap so nguyen x: "))

if (x>0):
    print(f"{x} la so duong")
elif(x==0):
    print(f"{x} la so khong")
else:
    print(f"{x} la so am")

if (x%2==0):
    print(f"{x} la so chan")
else:
    print(f"{x} la so le")

if (x > 10 or x < 0):
    print("Diem so khong hop le")
elif (x >= 9):
    print("Xep loai: Xuat sac")
elif (x >= 8):
    print("Xep loai: Gioi")
elif (x >= 7):
    print("Xep loai: Kha")
elif (x >= 5):
    print("Xep loai: Trung binh")
else:
    print("Xep loai: Yeu")    

print("Ket thuc chuong trinh")
    
