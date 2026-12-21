# 비교 연산자, 논리 연산자 (결과는 True / False)
score = 85
age = 17

# 비교 연산자
print(score >= 80)    # 이상 → True
print(score == 100)   # 같다 (=는 대입이라 비교는 ==) → False
print(age != 20)      # 다르다 → True

# 논리 연산자 (&&, || 말고 and, or, not)
print(score >= 80 and age >= 16)   # 둘 다 참이어야 True
print(score >= 90 or age >= 16)    # 하나만 참이어도 True
print(not (score < 60))            # 참·거짓 뒤집기 → True

# 0, 빈 문자열, 빈 리스트는 False / 나머지는 True
print(bool(0))        # False
print(bool(42))       # True
print(bool(""))       # False
print(bool("Hello"))  # True
print(bool([]))       # False