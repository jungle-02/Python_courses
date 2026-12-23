""" Su dung vong lap for co ban """

# Vong lap tu [0;n), moi lan tang 1 don vi 
for i in range(10):
    print(i, end = " ")
print()

# Tinh tong tu 0->n
n = int(input("Nhap n: "))
tong = 0
for i in range(n+1):
    tong += i
print(f"Tong tu 0 den {n} la: {tong}")

# Vong lap for co buoc tang tuy chinh
for i in range(0, 10, 2):
    print(i, end = " ")
print()     

for i in range(10, 0, -1):
    print(i, end = " ")
print()    

# Vong lap for duyet qua cac phan tu cua list bang 2 cach 
colors = ["red", "green", "orange"]
for color in colors:
    print(color, end = " ")
print()

for i in range(len(colors)):
    print (colors[i], end = " ")
print()    
