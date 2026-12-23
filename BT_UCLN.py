""" Tim uoc chung lon nhat cua 2 so a, b. 
Xay dung ham: gcd(a,b) -> tra ve UCLN """

def gcd(a, b):
    a = abs(a)
    b = abs(b)
    if (a == 0) or (b == 0):
        return a + b
    else:
        while (a != b):
            if (a > b):
                a -= b
            else:
                b -= a
        return a

a = int(input("Nhap so nguyen a: "))
b = int(input("Nhap so nguyen b: "))
print(f"Uoc chung lon nhat cua {a} va {b} la: {gcd(a, b)}")         





    

















         








