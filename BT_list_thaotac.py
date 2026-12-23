""" Nhap vao mot day (n) so tu ban phim, sau do xay dung cac ham: 
1 - Nhap vao day so (n, list_number); 
2 - Xuat day so vua nhap ra man hinh (list_number); 
3 - Tinh tong cac phan tu trong day so (list_number); 
4 - Xuat cac phan tu trong day so co gia tri la so chan (list_number); 
5 - Sap xep day so theo thu tu tang dan (list_number); 
0 - Thoat chuong trinh
"""

# Khai bao bien 
list_number = []

# Khai bao ham
def nhap (n, list_number):
    for i in range(n):
        number = int(input(f"list_number[{i}] = "))
        list_number.append(number)
def xuat (list_number):
    print("Day so vua nhap la: ", end="")
    for i in range(len(list_number)):
        print(list_number[i], end = " ")
    print()   
def tinhTong(list_number):
    tong = 0
    for x in list_number:
        tong += x
    print(f"Tong cua day so la: {tong}")
def xuatChan(list_number):
    print("Cac phan tu so chan trong day: ", end="")
    for x in list_number:
        if (x % 2 == 0):
            print(x, end = " ")
    print()
def sapXepTang(list_number):
    list_number.sort()
    print("Day so sau khi sap xep tang dan: ", end="")
    for x in list_number:
        print(x, end = " ")
    print()

# Main
while True:
    print("Chuong trinh thao tac voi day so nguyen")
    print("1 - Nhap vao day so (n, list_number)")
    print("2 - Xuat day so vua nhap ra man hinh (list_number)")
    print("3 - Tinh tong cac phan tu trong day so (list_number)")
    print("4 - Xuat cac phan tu trong day so co gia tri la so chan (list_number)")
    print("5 - Sap xep day so theo thu tu tang dan (list_number)")
    print("0 - Thoat chuong trinh")

    chon = int(input("Nhap vao lua chon cua ban: "))

    if chon == 1:
        n = -1
        while n <= 0:
            n = int(input("Nhap vao so phan tu cua day so: "))
        nhap(n, list_number)
        input("Nhan Enter de tiep tuc...")
    elif chon == 2:
        xuat(list_number)
        input("Nhan Enter de tiep tuc...")
    elif chon == 3:
        tinhTong(list_number)
        input("Nhan Enter de tiep tuc...")
    elif chon == 4:
        xuatChan(list_number)
        input("Nhan Enter de tiep tuc...")
    elif chon == 5:
        sapXepTang(list_number)
        input("Nhan Enter de tiep tuc...")
    elif chon == 0:
        print("Thoat chuong trinh.")
        break
    else:
        print("Lua chon khong hop le. Vui long chon lai.")