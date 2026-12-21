''' 
# 실행문이 함께 있는 모듈 (문제 발생 버전)
PI = 3.14
def area(r):
    print("반지름이 {}인 원의 넓이: {}".format(r, r*r*PI))

    area(4) # 최상위 실행문 - import할 때 같이 실행돼버림.
'''

# if __name__ == "__main__" 가드로 문제 해결
PI = 3.14
def area(r):
    print("반지름이 {}인 원의 넓이: {}".format(r, r*r*PI))

if __name__ == "__main__": # 직접 실행할 때만 True
    area(4) # import될 땐 실행 안 됨.