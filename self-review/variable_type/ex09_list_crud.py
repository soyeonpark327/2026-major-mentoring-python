# 리스트 - 순서 있음, 변경 가능 (추가·조회·수정·삭제)
nums = list(range(3))     # [0, 1, 2]

# 추가
nums.append(10)           # 맨 끝에 하나 추가 → [0, 1, 2, 10]
nums.insert(1, 99)        # 1번 자리에 삽입 → [0, 99, 1, 2, 10]
nums.extend([20, 30])     # 여러 개 한 번에 추가 → [0, 99, 1, 2, 10, 20, 30]

# 조회
print(nums[0])            # 0
print(10 in nums)         # 있으면 True
print(len(nums))          # 요소 개수 → 7

# 수정
nums[1] = 50              # [0, 50, 1, 2, 10, 20, 30]

# 삭제
nums.remove(50)           # 값으로 삭제 → [0, 1, 2, 10, 20, 30]
print(nums.pop())         # 마지막 꺼내면서 삭제 → 30
del nums[0]               # 번호로 삭제 → [1, 2, 10, 20]
print(nums)               # [1, 2, 10, 20]