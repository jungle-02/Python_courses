""" Thao tac nhap xuat file .txt trong Python """

# open("filename.txt", "mode"): tao, mo file
# "x": tao file moi, bao loi neu file da ton tai
try: 
    f = open("File_nhapxuat.txt", "x")
except Exception as e:
    print(e)

# "w": ghi file, ghi de len file, xoa noi dung cu
# "a": noi vao file, khong xoa noi dung cu
try:
    # with open() -> tu dong dong file sau khi thuc hien xong
    with open("File_nhapxuat.txt", "w") as f:
        f.write("Xin chao cac ban\n")
except Exception as e:
    print(e)

try:
    # with open() -> tu dong dong file sau khi thuc hien xong
    with open("File_nhapxuat.txt", "a") as f:
        f.write("Xin chao cac ban\n")
except Exception as e:
    print(e)    


# "r": doc file
try:
    # with open() -> tu dong dong file sau khi thuc hien xong
    with open("File_nhapxuat.txt", "r") as f:
        # read(): doc toan bo noi dung trong file, tra ve string
        noidung = f.read()
        print(noidung)
except Exception as e:
    print(e)    

try:
    # with open() -> tu dong dong file sau khi thuc hien xong
    with open("File_nhapxuat.txt", "r") as f: 
        # readlines(): doc tung dong trong file, tra ve list
        list_noidung = f.readlines()
        print(list_noidung)
        i = 1
        for noidung in list_noidung:
            print(f"Dong {i}: {noidung}")
            i += 1
except Exception as e:
    print(e)

try:
    # with open() -> tu dong dong file sau khi thuc hien xong
    with open("File_nhapxuat.txt", "r") as f:
        # readline(): doc dong thu nhat trong file, tra ve string
        noidung = f.readline()
        print(noidung)
except Exception as e:
    print(e)



# Khi lam viec voi tieng Viet, can su dung encoding = utf-8
f = open("File_nhapxuat.txt", encoding="utf-8")
f = open("File_nhapxuat.txt", "r", encoding="utf-8")

