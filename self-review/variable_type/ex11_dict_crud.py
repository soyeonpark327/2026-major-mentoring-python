# 딕셔너리 - 키:값 쌍으로 저장, 키로 찾음
student = {"name": "김철수", "age": 17, "score": 95}

# 조회
print(student["name"])               # 김철수
print(student.get("grade"))          # 없는 키여도 오류 X → None
print(student.get("grade", "없음"))   # 없으면 기본값 → 없음

# 추가·수정 (키 없으면 추가, 있으면 수정)
student["school"] = "미림고"   # 추가
student["age"] = 18           # 수정
print(student)

# 삭제
del student["score"]
print(student.pop("school"))   # 값 꺼내면서 삭제 → 미림고

# 전체 조회
print(student.keys())     # 키만 → dict_keys(['name', 'age'])
print(student.values())   # 값만 → dict_values(['김철수', 18])
print("name" in student)  # 키가 있으면 True