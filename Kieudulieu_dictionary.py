""" Thao tac co ban voi kieu du lieu dictionary """

# Dictionary la kieu du lieu co cau truc key-value, trong do key la duy nhat va value co the trung nhau
# Dictionary co hinh thuc giong struct 
# Dictionary duoc khai bao bang dau ngoac nhon {} va co cac khoa va gia tri

# Khai bao dictionary
sinhVien = {
    "hoVaTen": "NGUYEN VAN A",
    "maLop": "DH01",
    "diemTrungBinh": 8.5
}

# Truy cap cac muc bang cap [] hoac phuong thuc get()
print(sinhVien)
print(sinhVien["hoVaTen"])
print(sinhVien.get("maLop"))

# Thay doi gia tri bang cap [] hoac phuong thuc update()
# update() can truyen vao dictionary
sinhVien["maLop"] = "DH02"
sinhVien.update({"maLop": "DH03", "diemTrungBinh": 8.6})
print(sinhVien)

# Them cac muc moi vao dictionary bang cap [] hoac phuong thuc update()
# key moi se duoc them vao dictionary, neu key da ton tai thi gia tri se duoc cap nhat
sinhVien["namHoc"] = 2025
sinhVien.update({"noiSinh": "Tra Vinh"})
print(sinhVien)

# Loai bo cac muc trong dictionary bang phuong thuc pop(), popitem(), clear() hoac tu khoa del
# pop() can truyen vao key de xoa muc tuong ung
# popitem() khong can truyen vao key, no se xoa muc cuoi cung trong dictionary
# clear() khong can truyen vao key, no se xoa tat ca cac muc trong dictionary 
sinhVien.pop("namHoc")
sinhVien.popitem()
sinhVien.clear()
print(sinhVien)
# del sinhVien["hoVaTen"]
# print(sinhVien)

sinhVien = {
    "hoVaTen": "NGUYEN VAN A",
    "maLop": "DH01",
    "diemTrungBinh": 8.5
}

# Duyet cac phan tu 
# In tat ca cac key
for x in sinhVien:
    print(x)
# In ra cac gia tri bang phuong thuc values()
for x in sinhVien.values():
    print(x)    
# In ra cac cap key-value bang phuong thuc items()
for x,y in sinhVien.items():
    print(x,y)













         








