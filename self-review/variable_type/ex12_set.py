# 셋 - 중복 없음, 순서 없음
numbers = [1, 2, 2, 3, 3, 3, 4]
unique = set(numbers)   # 리스트를 셋으로 바꾸면 중복 자동 제거
print(unique)        # {1, 2, 3, 4}

# 집합 연산
s3 = {3, 6, 9, 12}
s4 = {4, 8, 12, 16}
print(s3 & s4)       # 교집합 → {12}
print(s3 | s4)       # 합집합 → {3, 4, 6, 8, 9, 12, 16}
print(s3 - s4)       # 차집합 → {3, 6, 9}
print(s3 ^ s4)       # 대칭 차집합(겹치는 것만 빼고) → {3, 4, 6, 8, 9, 16}

# 요소 추가/삭제
game_set = {"Tetris", 1942, 2048}
game_set.add("Fifa")    # 추가
print(game_set)
game_set.remove(1942)   # 삭제
print(game_set)