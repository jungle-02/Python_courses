""" Xay dung 1 tu dien bang kieu du lieu dictionary co cac chuc nang sau (nguoi dung lua chon chuc nang thong qua menu): 
1 - Them mot tu vung moi (kem nghia cua tu vung) vao tu dien; 
2 - Tra cuu y nghia cua 1 tu vung; 
3 - Cap nhat y nghia cho 1 tu vung; 
4 - Cho phep nguoi dung xoa di mot tu vung trong tu dien; 
5 - Cho phep nguoi dung xoa toan bo tu vung; 
6 - Cho phep nguoi dung in ra toan bo tu vung;
7 - Cho phep nguoi dung in ra toan bo tu dien theo cau truc: "TU VUNG" : "Y NGHIA";
8 - Ket thuc chuong trinh """

tuDien = {}

while (True):
    print("Chuong trinh xay dung tu dien")
    print("1 - Them mot tu vung moi (kem nghia cua tu vung) vao tu dien")
    print("2 - Tra cuu y nghia cua 1 tu vung")
    print("3 - Cap nhat y nghia cho 1 tu vung")
    print("4 - Cho phep nguoi dung xoa di mot tu vung trong tu dien")
    print("5 - Cho phep nguoi dung xoa toan bo tu vung")
    print("6 - Cho phep nguoi dung in ra toan bo tu vung")
    print("7 - Cho phep nguoi dung in ra toan bo tu dien theo cau truc: 'TU VUNG' : 'Y NGHIA'")
    print("8 - Ket thuc chuong trinh ")

    sel = int(input("Nhap lua chon cua ban: "))

    if (sel == 1):
        tuVung = input("Nhap tu vung: ")
        yNghia = input("Nhap y nghia cua tu vung tren: ")
        tuDien.update({tuVung: yNghia})
        print("Tu vung moi da duoc them vao tu dien.")
        input("Nhan Enter de tiep tuc...")
    elif (sel == 2):
        tuVung = input("Nhap tu vung can tra cuu: ")
        if tuVung in tuDien:
            print("Y nghia cua tu", tuVung, "la", tuDien[tuVung])
        else:
            print("Tu vung khong ton tai trong tu dien.")
        input("Nhan Enter de tiep tuc...")
    elif (sel == 3):
        tuVung = input("Nhap tu vung can cap nhat y nghia: ")
        if tuVung in tuDien:
            yNghia = input("Nhap y nghia moi cua tu vung tren: ")
            tuDien[tuVung] = yNghia
            print("Y nghia cua tu", tuVung, "da duoc cap nhat.")
        else:
            print("Tu vung khong ton tai trong tu dien.")
        input("Nhan Enter de tiep tuc...")
    elif (sel == 4):
        tuVung = input("Nhap vao tu vung can xoa: ")
        if tuVung in tuDien:
            tuDien.pop(tuVung)
            print("Tu vung da duoc xoa khoi tu dien.")
        else:
            print("Tu vung khong ton tai trong tu dien.")
        input("Nhan Enter de tiep tuc...")
    elif (sel == 5):
        tuDien.clear()
        print("Toan bo tu vung da duoc xoa khoi tu dien.")
        input("Nhan Enter de tiep tuc...")
    elif (sel == 6):
        print("Toan bo tu vung trong tu dien:")
        for x in tuDien:
            print(x)
        input("Nhan Enter de tiep tuc...")
    elif (sel == 7):
        print("Toan bo tu dien theo cau truc: 'TU VUNG' : 'Y NGHIA'")
        for x, y in tuDien.items():
            print(x,":",y)
        input("Nhan Enter de tiep tuc...")
    elif (sel == 8):
        print("Ket thuc chuong trinh.")
        break
    else:
        print("Lua chon khong hop le. Vui long chon lai.")














         








