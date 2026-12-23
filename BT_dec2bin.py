""" Chuyen doi so thap phan sang nhi phan va nguoc lai su dung vong lap while """

sel = -1
while (sel != 0):
    print("Chon chuc nang: ")
    print("1: Chuyen doi so thap phan sang nhi phan")
    print("2: Chuyen doi so nhi phan sang thap phan")
    print("0: Thoat")

    sel = int(input("Nhap lua chon cua ban: "))

    if (sel == 0):
        print("Thoat chuong trinh.")
    elif (sel == 1):            
        # Nhap n (n>0)
        n = -1
        while (n<=0):
            n = int(input("Nhap so n (n>0): "))
        print(f"So thap phan ban vua nhap la: {n}")

        # Chuyen doi so thap phan sang nhi phan
        # Chia lan luot cho 2, lay phan du cua moi lan chia va ghep vao chuoi nhi phan tu ben trai
        bin = ""
        while (n>0):
            du = n % 2
            bin = str(du) + bin 
            n //= 2

        print(f"So nhi phan tuong ung la: {bin}")

        input ("Nhan Enter de tiep tuc...")

    elif (sel == 2):
        # Nhap vao so nhi phan
        n2 = ""
        check = False

        while (check == False):
            n2 = input("Nhap vao so nhi phan: ")
            check = True

            for c in n2:
                if (c != '0' and c != '1'):
                    check = False
                    break           

        print("So nhi phan ban vua nhap la:", n2)

        kq=0
        for i in range(len(n2)):
            kq += int(n2[len(n2)-1-i]) * (2**(i))
        print(f"So thap phan tuong ung la: {kq}")

        input ("Nhan Enter de tiep tuc...")

    else:
        print("Lua chon khong hop le. Vui long chon lai.")    
        input ("Nhan Enter de tiep tuc...")



         








