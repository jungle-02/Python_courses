""" Xay dung chuong trinh rut tham trung thuong bang kieu du lieu set voi cac chuc nang:
1. Them mot so dien thoai vao thung phieu du thuong; 
2. Xoa mot so dien thoai ra khoi thung phieu du thuong; 
3. Quay so ngau nhien lay ra mot so dien thoai trung thuong """

# Thu vien random
import random

# Khai bao set
thungPhieu = set()

# Vong lap
while (True):
    print("--------------------MENU-------------------")
    print("Vui long lua chon chuc nang:")
    print("1 - Them mot so dien thoai vao thung phieu du thuong")
    print("2 - Xoa mot so dien thoai ra khoi thung phieu du thuong")
    print("3 - Quay so ngau nhien lay ra mot so dien thoai trung thuong")
    print("4 - Ket thuc chuong trinh")
    print("Thung phieu hien tai: ", thungPhieu)

    luaChon = int(input("Lua chon cua ban: "))
    if (luaChon == 1):
        soDienThoai = input("Nhap vao so dien thoai cua ban: ") 
        thungPhieu.add(soDienThoai)
        input("Nhan Enter de tiep tuc...")
    elif (luaChon == 2):
        soDienThoai = input("Nhap vao so dien thoai can xoa: ") 
        thungPhieu.discard(soDienThoai)
        input("Nhan Enter de tiep tuc...")
    elif (luaChon == 3):
        # Do set khong co thu tu co dinh nen phai tu gan vi tri cho moi phan tu roi tim dung vi tri trung voi vi tri random
        index = random.randint(0, len(thungPhieu)-1) 
        i = 0
        for x in thungPhieu:
            if (i == index):
                break
            i += 1
        print("So dien thoai trung thuong la: ", x)    
        thungPhieu.discard(x)
        input("Nhan Enter de tiep tuc...")
    elif (luaChon == 4):
        break
    else:
        print("Lua chon khong hop le. Vui long chon lai!")       
        input("Nhan Enter de tiep tuc...") 










         








