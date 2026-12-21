# 네임스페이스: 함수 이름이 같아도 모듈명으로 구분
import bird
import lion
bird.wild() # 새는 동물입니다.
lion.wild() # 사자는 동물입니다. (같은 wild()인데 충돌 X)