""" Thao tac voi kieu du lieu set """
# Set tuong tu nhu tupple, nhung khong co cac phan tu trung lap va khong co thu tu cac phan tu; co the them/xoa cac phan tu trong set
# Set dinh nghia bang dau ngoac nhon {}

# Tao set
monHoc = {"Toan", "Van", "Anh", "Ly", "Hoa", "Sinh", "Su", "Dia", "GDCD", "Cong nghe","The duc", "GDQP"}
print(monHoc)

# Duyet qua danh sach cac phan tu trong set
for x in monHoc:
    print(x)

# Them 1 phan tu vao set bang phuong thuc add() va nhieu phan tu bang phuong thuc update()
# Neu phan tu da ton tai trong set thi khong them vao nua
monHoc.add("Tin")
print(monHoc)

hocThem = {"Anh", "Dan Piano"}
monHoc.update(hocThem)
print(monHoc) 

# Them list vao set -> tra ve set
hocPhuDao = ["Vo thuat", "Mua", "Vo thuat"]
monHoc.update(hocPhuDao)
print(monHoc)

# Xoa 1 phan tu trong set bang phuong thuc remove() va discard()
# Neu phan tu khong ton tai trong set thi remove() se bao loi, con discard() thi khong bao loi
monHoc.remove("Dan Piano")
print(monHoc)
monHoc.discard("Dan Piano")
print(monHoc)

# Xoa phan tu dau tien trong set bang phuong thuc pop() -> tra ve phan tu bi xoa
monHoc.pop()
print(monHoc)

# Xoa sach phan tu bang phuong thuc clear()
monHoc.clear()
print(monHoc)

# Xoa set bang tu khoa del -> set bien mat va khong the truy cap nua (loi)
del monHoc
#print(monHoc)









         








