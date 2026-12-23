""" Su dung try-except de bat loi, yeu cau nguoi dung nhap lai du lieu hop le """
# try:
#     # Code co the gay ra loi
# except:
#     # Hanh dong khi loi xay ra
# else:
#     # Hanh dong khi khong co loi xay ra
# finally:
#    # Hanh dong duoc thuc hien bat ke loi xay ra hay khong

# Neu nhap vao mot so nguyen, in ra ket qua cong 5 voi so do. 
# Neu nhap vao ky tu, chuong trinh bao loi va dung lai.
# a = int(input("Nhap vao so nguyen a: "))
# print(str(a), "+ 5 =", str(a + 5))

# Xuat dong "Nhap du lieu khong hop le!" khi nguoi dung nhap vao ky tu thay vi so nguyen.
# try:
#     a = int(input("Nhap vao so nguyen a: "))
#     print(str(a), "+ 5 =", str(a + 5))
# except:
#     print("Nhap du lieu khong hop le!")

# try:
#     a = int(input("Nhap vao so nguyen a: "))
#     print(str(a), "+ 5 =", str(a + 5))
# except Exception as e: # Luu loi vao bien e de in ra thong tin loi
#     print(e)
# else: 
#     print("Khong co loi xay ra!")
# finally: 
#     print("Ket thuc chuong trinh!")    

while True:
    try:
        # Nhap vao chuoi -> chuyen sang so nguyen
        age = int(input("Nhap vao tuoi cua ban (1-100): "))

        # Neu nhap hop le thi thoat khoi vong lap
        if 1 <= age <= 100:
            break    

        else:
            print("Tuoi khong hop le! Vui long nhap lai.")

    except ValueError:
        print("Nhap du lieu khong hop le! Vui long nhap lai.")





