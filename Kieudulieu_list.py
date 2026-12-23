"""Dung kieu du lieu list de quan ly danh sach cac doi tuong.
List tuong duong voi mang trong cac ngon ngu khac """

# Tao list rong
emptyList = []

# Tao ra mot doi tuong list
emptyList2 = list()
print(emptyList)
print(emptyList2)

# Tao ra list co du lieu
colors = ["red", "green", "blue"]
print(colors)

# List co thu tu, vi tri cac phan tu duoc danh dau tu 0, tu trai sang phai
studentList = ["An", "Binh", "Ngan", "Vy"]
print(studentList[2])
print(studentList[0])

# Lay tat ca phan tu
print(studentList)
print(studentList[:])

# Lay phan tu tu vi tri [x;y) trong list
print(studentList[1:2]) # "Binh"
print(studentList[0:2]) # "An", "Binh"
print(studentList[2:4]) # "Ngan", "Vy"

# Them phan tu vao cuoi list bang phuong thuc append()
studentList.append("Thien")
print(studentList)

studentList[len(studentList):] = ["Thanh"]
print(studentList)

# Chen phan tu vao vi tri bat ky bang phuong thuc insert()
studentList.insert(2, "Ngoc")
print(studentList)

# So luong phan tu co trong list bang ham len()
print(f"So luong phan tu trong list: {len(studentList)}")

# Dem so lan xuat hien cua phan tu trong list bang phuong thuc count()
print(f"Dem Ngoc: {studentList.count('Ngoc')}")
print(f"Dem Thanh: {studentList.count('Thanh')}")
print(f"Dem Nhu: {studentList.count('Nhu')}")

# Xoa phan tu theo gia tri bang phuong thuc remove()
# Moi lan chay, phuong thuc remove() chi xoa phan tu dau tien trong list co gia tri trung khop
# Neu khong tim thay phan tu co gia tri trung khop, phuong thuc remove() se sinh ra loi ValueError
# Kiem tra phan tu co ben trong list bang toan tu in
if "Thanh" in studentList:
    studentList.remove("Thanh")

print(studentList)

# Xoa phan tu theo vi tri bang phuong thuc pop()
studentList.pop(0)
print(studentList)

# Dao nguoc list bang phuong thuc reverse()
studentList.reverse()
print(studentList)

# Sap xep list theo thu tu tang dan bang phuong thuc sort()
studentList.sort()
print(studentList)

numbers = [7, 5, 1, 9, 0, 5, 7]
numbers.sort()
print(numbers)

# Sap xep list theo thu tu giam dan bang phuong thuc sort() ket hop voi tham so reverse=True
studentList.sort(reverse=True)
print(studentList)
numbers.sort(reverse=True)
print(numbers)

# Xoa sach du lieu trong list bang phuong thuc clear()
studentList.clear()
print(studentList)