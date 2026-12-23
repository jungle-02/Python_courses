""" Cac toan tu so sanh/logic trong Python """

x=int(input("x = "))
y=int(input("y = "))

# So sanh
# True hoac False
print(f"{x} < {y} la {x < y}")
print(f"{x} > {y} la {x > y}")
print(f"{x} == {y} la {x == y}")
print(f"{x} != {y} la {x != y}")
print(f"{x} <= {y} la {x <= y}")
print(f"{x} >= {y} la {x >= y}")

# Logic
z=int(input("z = "))
print(f"({x} < {y}) and ({y} < {z}) la {(x < y) and (y < z)}")
print(f"({x} < {y}) or ({y} < {z}) la {(x < y) or (y < z)}")
print(f"not ({x} > {z}) la {not(x>z)}")

