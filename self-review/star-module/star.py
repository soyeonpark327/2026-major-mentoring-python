# 별 찍기 모듈
def makestar(c, r): # c = 한 줄에 별 개수, r = 줄 수
    for i in range(r): # r번 반복
        print("*" * c) # 문자열 * 숫자 = 반복

if __name__ == "__main__":
    makestar(4, 3)