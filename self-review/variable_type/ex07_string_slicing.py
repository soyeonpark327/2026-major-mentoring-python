# 문자열 슬라이싱 - 문자열[시작:끝:간격], 끝 번호는 포함 안 됨
text = "Python Programming"
print(text[0:6])    # 0~5번 → Python
print(text[7:18])   # Programming
print(text[:5])     # 시작 생략하면 처음부터 → Pytho
print(text[7:])     # 끝 생략하면 끝까지 → Programming
print(text[:])      # 둘 다 생략 = 전체

text2 = "abcdefghij"
print(text2[::-1])  # 간격 -1이면 거꾸로 → jihgfedcba
print(text2[::2])   # 2칸씩 건너뛰기 → acegi