""" Thao tac voi kieu du lieu tupple """
# Tupple tuong tu nhu list, nhung khong the thay doi cac phan tu cua no sau khi da tao ra
# Tupple dinh nghia bang dau ngoac don ()

# Tao tupple
gioiTinh = ("Nam", "Nu")
lopHoc = (1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12)
traiCay = ("Tao", "Chuoi", "Tao", "Cam", "Man", "Dua hau")

# Truy cap
print(gioiTinh[0])
print(traiCay[0:2])

# Khong the thay doi cac phan tu cua tupple
# gioiTinh[0] = "Khac" # Loi

for x in traiCay:
    print(x)

# Noi 2 tupple bang phep +
y = (1, 2, 3) + (4, 5, 6)
print(y)

# Repeat tupple bang phep *
y = (1, 2, 3) * 3
print(y)

# Kiem tra phan tu co trong tupple hay khong bang phep in -> True/False
print("Tao" in traiCay)

# Dem so luong phan tu trong tupple bang ham len()
print(len(traiCay))

# Dem so lan xuat hien cua 1 phan tu trong tupple bang phuong thuc count()
print(traiCay.count("Tao"))

# Tim min, max, sum bang ham min(), max(), sum()
print(min(lopHoc))
print(max(lopHoc))
print(sum(lopHoc))
print(min(gioiTinh))
print(max(traiCay))

# Sap xep tupple bang ham sorted() -> tra ve list
listTC = sorted(traiCay)
print("Kieu du lieu cua traiCay:", type(traiCay))
print("Kieu du lieu cua listTC:", type(listTC))
print(listTC)









         








