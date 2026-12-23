""" Thao tac co ban voi lambda function """
# Lambda function (ham an danh nho) duoc su dung khi ban muon tao ra mot ham ngan, chi can thuc hien 1 phep tinh hoac bieu thuc don gian, khong can tai su dung ham o nhieu vi tri -> tiet kiem thoi gian code
# Cu phap: lambda arguments: expression
# 1 ham lambda co the nhan vao nhieu arguments, nhung chi tra ve mot gia tri duy nhat la ket qua cua bieu thuc (expression) trong ham do

# Tao lambda function
ktsoChan = lambda a: (a % 2 == 0)
print(ktsoChan(5)) # tra ve False
print(ktsoChan(6)) # tra ve True

tinhTong = lambda a, b: (a + b)
print(tinhTong(5, 10)) # tra ve 15

# Su dung lambda function ben trong cac function
def hamMu(n):
    return lambda x: x ** n

binhPhuong = hamMu(2)
lapPhuong = hamMu(3)
print(binhPhuong(5))
print(lapPhuong(5))

# Ket hop voi ham map()
# map(function, iterable): Ap dung function cho moi phan tu trong iterable (list, tuple, set, dict) -> tra ve doi tuong map co the duoc chuyen doi sang list, tuple, set, dict
a  = [1, 2, 3, 4, 5]
b = list(map(lambda x: x ** 2, a))
print(b)

# Ket hop voi ham filter()
# filter(function, iterable): Giu lai cac phan tu trong iterable dua tren function -> tra ve doi tuong filter co the duoc chuyen doi sang list, tuple, set, dict
c = list(filter(lambda x: x % 2 == 0, a))
print(c)

# Ket hop voi phuong thuc sorted()
# list.sorted(key=function): Sap xep cac phan tu trong iterable dua tren function -> tra ve list
a = [-5, 2, -1, 4, 3]

# Sap xep theo gia tri tuyet doi
a.sort(key = lambda x: abs(x))
print(a) 

# Sap xep theo gia tri cua phan tu thu 2
a = [(1, 5), (3, 2), (2, 8), (4, 1)]
a.sort(key = lambda x: x[1])
print(a)