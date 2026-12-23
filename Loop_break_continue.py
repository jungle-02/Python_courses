""" Su dung lenh break de ngat vong lap va lenh continue de bo qua cac lan lap khong mong muon """

# Break trong for
for i in range(10):
    print(i, end = " ")
    if (i>5):
        break
print()

# Break trong while
n=100
while (n>0):
    print(n, end = " ")
    n //= 2
    if (n<50):
        break
print()

# Break trong vong lap long nhau
# Break chi thoat ra 1 vong lap gan nhat
for i in range(2,10):
    for j in range(1,11):
        print(f"{i} x {j} = {i*j}")
        if (j>5):
            break
    print()    

# Continue trong for (in ra so le)
# Continue bo qua phan con lai cua vong lap va tiep tuc vong lap tiep theo
for i in range(10):
    if (i%2==0):
        continue
    print(i, end = " ")   
print()    






         








