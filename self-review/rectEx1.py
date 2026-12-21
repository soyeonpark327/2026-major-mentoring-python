'''
# 사각형 넓이 모듈 (실습1 - 가드 없음)
def rect(width, height): # 가로, 세로 받아서 넓이 출력
    print("가로가 {} 세로가 {}인 사각형의 넓이: {}".format(width, height, width*height))

    rect(3, 5) # import해도 이 줄이 실행 됨.
'''

# 사각형 넓이 모듈 (실습2 - 가드 적용)
def rect(width, height):
    print("가로가 {} 세로가 {}인 사각형의 넓이: {}".format(width, height, width*height))

    if __name__ == "__main__": # 직접 실행할 때만
        rect(3, 5)