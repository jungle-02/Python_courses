""" Xuat chuoi Hello, World! bang lenh print """

# Cac loai print
print()
print(5)
print("Hello, World!")

# Tren cung 1 dong thi can ; de phan cach cac lenh
print(6); print("Hello, World!")

# sep -> tuy chon ngan cach
# default: sep=" "
print("Xin", "Chao", "Trung", "Le", 1234)
print("Xin", "Chao", "Trung", "Le", 1234, sep=",");

# end -> tuy chon ket thuc
# default: end="\n"
print("Xin", "Chao")
print("Trung Le")

print("Xin", "Chao", end=":")
print(" Trung Le")

# print theo dang truyen du lieu vao
print("Ten = {}, Ho = {}".format("Trung","Le"))