# range(시작, 끝, 간격) - 끝 숫자는 포함 안 됨
print(list(range(5)))           # 0부터 4까지 → [0, 1, 2, 3, 4]
print(list(range(2, 7)))        # 2부터 6까지 → [2, 3, 4, 5, 6]
print(list(range(0, 11, 2)))    # 2씩 증가(짝수) → [0, 2, 4, 6, 8, 10]
print(list(range(1, 11, 2)))    # 홀수 → [1, 3, 5, 7, 9]
print(list(range(10, 0, -1)))   # 간격 -1이면 거꾸로 → [10, 9, ..., 1]

big = range(1000000)            # 숫자를 미리 다 저장 안 해서 메모리 효율적
print(type(big))                # <class 'range'>