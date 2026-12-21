# 튜플 - 순서 있음, 변경 불가
student = ("김철수", 17, "2학년") # 패킹: 여러 값을 하나로 묶음
print(student)            # ('김철수', 17, '2학년')

name, age, grade = student # 언패킹: 하나씩 풀어서 변수에 저장
print(name, age, grade)   # 김철수 17 2학년

name, *rest = student     # *붙은 변수가 나머지를 리스트로 받음
print(name)               # 김철수
print(rest)               # [17, '2학년']

# 값 교환 (임시 변수 필요 없음)
x, y = 100, 200
x, y = y, x
print(x, y)               # 200 100

t = (1, 2, 3)
# t[0] = 10  → 튜플은 수정 불가라 TypeError 발생!