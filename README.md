# 2026 전공 멘토링 Python

2026 미림 전공 멘토링에서 실습한 파이썬 코드와 혼자 복습한 코드입니다.

## 폴더 구성

| 폴더 | 내용 |
| --- | --- |
| [Day1](Day1) | 1일차: 출력, 변수, 자료형, 형 변환, 주석, 연산자 |
| [Day2](Day2) | 2일차: `type()`, 인덱스, 슬라이싱, 문자열 포매팅 |
| [self-review](self-review) | 복습: 자료형 정리, 모듈, 패키지 |

## Day1

| 파일 | 내용 |
| --- | --- |
| [Hello.py](Day1/Hello.py) | 첫 출력 (`print`) |
| [variable.py](Day1/variable.py) | 변수와 상수 |
| [type.py](Day1/type.py) | 숫자, 문자열, 불 자료형 |
| [change.py](Day1/change.py) | 형 변환 (`int`, `float`, `str`) |
| [comment.py](Day1/comment.py) | 한 줄 주석, 여러 줄 주석 |
| [operator.py](Day1/operator.py) | 산술, 비교, 논리 연산자 |
| [AAO.py](Day1/AAO.py) | 변수로 연산하기, 복합 대입 연산자 |

## Day2

| 파일 | 내용 |
| --- | --- |
| [type.py](Day2/type.py) | `type()`으로 자료형 확인 |
| [string.py](Day2/string.py) | 문자열 자료형 확인 |
| [index.py](Day2/index.py) | 인덱스로 값 꺼내기 |
| [slicing.py](Day2/slicing.py) | 슬라이싱 |
| [nagative.py](Day2/nagative.py) | 음수 인덱스 슬라이싱 |
| [specifier.py](Day2/specifier.py) | 서식 지정자 (`%d`, `%f`, `%s` 등) |
| [format_func.py](Day2/format_func.py) | `format()` 함수 |
| [f_string.py](Day2/f_string.py) | f-문자열 |

## self-review

| 폴더 / 파일 | 내용 |
| --- | --- |
| [variable_type](self-review/variable_type) | 변수, 연산자, 문자열, 리스트, 튜플, 딕셔너리, 셋, `range` 정리 (ex01~ex15) |
| [greets](self-review/greets) | `import`하는 여러 가지 방법 |
| [star-module](self-review/star-module) | 별 찍기 모듈 만들어서 불러오기 |
| [circle](self-review/circle) | 실행문이 있는 모듈과 함수만 있는 모듈 비교 |
| [bird-lion](self-review/bird-lion) | 네임스페이스 (이름이 같은 함수를 모듈명으로 구분) |
| [nature-animals](self-review/nature-animals) | 패키지와 `__all__` |
| [nameEx1.py](self-review/nameEx1.py), [name_main.py](self-review/name_main.py) | `__name__` 변수 |
| [rectEx1.py](self-review/rectEx1.py), [rect_main.py](self-review/rect_main.py) | 사각형 넓이 모듈 |
| [math_module.py](self-review/math_module.py) | `math` 표준 라이브러리 |

## 실행 방법

Python 3가 필요합니다. 파일이 있는 폴더로 이동해서 실행합니다.

```bash
cd Day2
python3 index.py
```

모듈을 `import`하는 예제는 불러오는 파일과 같은 폴더에서 실행해야 합니다.
