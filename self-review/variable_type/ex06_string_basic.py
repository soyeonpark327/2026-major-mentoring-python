# 문자열 자료형 (작은따옴표 또는 큰따옴표로)
hello = 'Hello World'
greeting = "안녕하세요" # 둘 다 결과는 똑같음

# 이스케이프 문자 - \n은 줄바꿈
text = "첫 번째 줄\n두 번째 줄"
print(text)

# f-string - 따옴표 앞에 f, {변수명} 자리에 값이 들어감
name = "김철수"
age = 25
score = 85.7
message = f"이름: {name}, 나이: {age}, 점수: {score:.1f}" # :.1f는 소수점 1자리까지
print(message)

# 문자열 연결(+)과 반복(*)
full_name = "김" + "철수" # 김철수
laugh = "하" * 5 # 하하하하하
print(full_name, laugh)