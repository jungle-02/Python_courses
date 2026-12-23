""" Thao tac voi ham co ban """

# Khai bao ham bang tu khoa def
def xinChao0():
    print("Xin chao cac ban!")

# Goi ham
xinChao0()

# Doi so duoc dat trong cap ngoac don ()
def xinChao(hoVaTen):
    print("Xin chao", hoVaTen)
xinChao("Trung Le")    

# Doi voi nhieu doi so, moi doi so cach nhau bang dau phay
def xinChao2(ho, chuLot, ten):
    print("Xin chao", ho, chuLot, ten)
    print("Xin chao", ho)
xinChao2("Le", "Van", "Teo")

# Khi khong xac dinh duoc so luong doi so, chung ta co the su dung dau *
def thoiKhoaBieu(*monHoc):
    print("Mon 1:", monHoc[0])
    print("Mon 2:", monHoc[1])
thoiKhoaBieu("Toan", "Ly", "Hoa", "Van", "Su", "Dia")

def tinhTong(*giaTri):
    sum = 0
    for x in giaTri:
        sum += x
    print(sum)
tinhTong(1, 2)
tinhTong(1, 5, 7, 8, 9, 5)

# Su dung tu khoa cho nhieu doi so, them dau ** vao truoc tu khoa
# Khong can dung thu tu doi so, ham tu tim doi so theo ten
def hello(**hoVaTen):
    print("Xin chao", hoVaTen["ho"])
hello(ho = "Le", chuLot = "Van", ten = "Teo")
hello(ten = "A", chuLot = "Van", ho =" Nguyen")

# Su dung tu khoa return de tra ve gia tri
def tinhTich(*giaTri):
    tich = 1
    for x in giaTri:
        tich *= x
    return tich 
tich1 = tinhTich(1, 4, 6)
tich2 = tinhTich(7, 4, 6)
tong = tich1 + tich2
print(f"Tong cua tich 1 va tich 2 la: {tong}")    \


    

















         








