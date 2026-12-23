""" Su dung kieu du lieu string bang cac thao tac co ban (noi chuoi, cat chuoi, thay the chuoi, dem chuoi con, viet hoa viet thuong chuoi) """

# Noi chuoi bang phep +
s1 = "Xin chao"
s2 = "Trung Le"
s3 = s1 + " " + s2
print(s3)

# Tao chuoi nhieu dong 
chuoi_nhieu_dong = """
Dong 1
Dong 2
Dong 3
"""
print(chuoi_nhieu_dong)

# Repeat 1 chuoi bang phep *
chep_phat = "Em hua lam bai tap day du\n"
chep_phat_10 = chep_phat * 10
print(chep_phat_10)

# Kiem tra chuoi co thuoc chuoi khac
s1 = "Xin chao Trung Le"
s2 = "Trung"
s3 = "Hello"
if (s2 in s1):
    print(f"Chuoi '{s2}' la chuoi con cua chuoi '{s1}'")
else:
    print(f"Chuoi '{s2}' khong phai la chuoi con cua chuoi '{s1}'")
if (s3 in s1):
    print(f"Chuoi '{s3}' la chuoi con cua chuoi '{s1}'")
else:
    print(f"Chuoi '{s3}' khong phai la chuoi con cua chuoi '{s1}'")

# Viet hoa chu dau cua chuoi bang phuong thuc capitalize()
s = "hom nay troi dep qua!"
s = s.capitalize()
print(s)    

# Viet hoa toan bo chuoi bang phuong thuc upper()
s = s.upper()
print(s)

# Viet thuong toan bo chuoi bang phuong thuc lower()
s = s.lower()
print(s)

# Dem so luong chuoi con bang phuong thuc find()
# Tra ve -1 neu khong tim thay, nguoc lai tra ve vi tri dau tien cua chuoi con trong chuoi
s = "Lap trinh Python la xu huong hien nay. Ban nen hoc lap trinh Python."
print(s.find("Python"))

# Thay the chuoi bang phuong thuc replace()
s = s.replace("Python", "Java")
print(s)

# Cat chuoi thanh 1 list bang phuong thuc split()
list1 = s.split(" ")
print(list1)

# Format (kieu cu vs kieu moi)
print("{0} + {1} = {2}".format(5, 7, 5+7))
print(f"{5} + {7} = {5+7}")

# Lay chuoi con tu [0;n)
print(s[0:10])



