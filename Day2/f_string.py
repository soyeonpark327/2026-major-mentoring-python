'''
문자열 포매팅 중,
f-문자열 형식: print(f"문자열{변수명1}문자열{변수명2}...")
'''

name = "Python"
a = 2
b = 3
pi = 3.141592

print(f"Hello {name}") # Hello Python
print(f"{a} + {b}") # 2 + 3
print(f"{a} + {b} = {a + b}") # 2 + 3 = 5
print(f"{pi:.2f}") # 3.14
print(f"{a:05d}") # 00002
print(f"{name.upper()}") # PYTHON