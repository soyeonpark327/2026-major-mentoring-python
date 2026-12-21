# 문자열 메서드 (문자열.메서드() 형태로 씀)
text = " Hello World "
print(len("Python"))          # len()은 글자 수 → 6
print(text.strip())           # 양쪽 공백 제거 → Hello World
print(text.strip().upper())   # 대문자로 → HELLO WORLD
print(text.strip().lower())   # 소문자로 → hello world

# 문자열 검색
email = "user@gmail.com"
print("@" in email)              # 포함돼 있으면 True
print(email.find("@"))           # 위치(인덱스) 찾기 → 4
print(email.startswith("user"))  # user로 시작? → True
print(email.endswith(".com"))    # .com으로 끝? → True

# 대체, 분리
data = "홍길동,17,2학년"
print(data.replace(",", " "))   # 쉼표를 공백으로 바꿈 → 홍길동 17 2학년
print(data.split(","))          # 쉼표 기준으로 나눠서 리스트로 → ['홍길동', '17', '2학년']