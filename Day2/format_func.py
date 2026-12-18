'''
문자열 포매팅 방법 중에는 format() 함수와 f-문자열이라는 방식이 있음.
format() 함수 형식: print("문자열{인덱스}문자열{인덱스}...".format(값1,값2,...))
'''

print("{}".format(10)) # 10
print("{}".format("Hello")) # Hello
print("{0} + {1} = {2}".format(2, 3, 5)) # 2 + 3 = 5
print("{1} + {0} = {2}".format(2, 3, 5)) # 3 + 2 = 5