# type()으로 자료형 확인
age = 18
print(type(age))   # <class 'int'> 정수형
pi = 3.14
print(type(pi))    # <class 'float'> 실수형

age = age / 2      # 나누기(/) 결과는 실수 → 9.0
print(type(age))   # <class 'float'>

x = 10 + 3.14      # 정수 + 실수 = 실수
print(type(x))     # <class 'float'>
print(x)           # 13.14