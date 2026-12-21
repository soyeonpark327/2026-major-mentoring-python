# 복합 대입 연산자 (x += 3 은 x = x + 3 이랑 같음)
x = 10
print(x)    # 10
x += 5      # x = x + 5
print(x)    # 15
x -= 3      # x = x - 3
print(x)    # 12
x *= 2      # x = x * 2
print(x)    # 24

# 활용 - 카운터 (1씩 세기)
count = 0
count += 1
count += 1
print(count)   # 2

# 활용 - 누적 합계 (세미콜론 ;으로 한 줄에 여러 문장)
total = 0
total += 10; total += 20; total += 30
print(total)   # 60