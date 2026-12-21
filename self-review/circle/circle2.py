# 함수만 있는 모듈 (재사용형)
PI = 3.14
def area(r): # 반지름 r을 받아서 넓이 출력
    print("반지름이 {}인 원의 넓이: {}".format(r, r*r*PI))