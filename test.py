menu = ["피자", "햄버거", "샐러드", "콜라"]
# user_input = int(input("0: 피자, 1: 햄버거, 2: 샐러드, 3: 콜라 ==> "))
# order = menu[user_input]

# index error = 인덱스 번호를 잘못 입력했을 때 발생하는 오류
# value error = 값을 잘못 입력했을 때 발생하는 오류
# type error = 타입을 잘못 입력했을 때 발생하는 오류
# key error = 키를 잘못 입력했을 때 발생하는 오류
# attribute error = 속성을 잘못 입력했을 때 발생하는 오류
# syntax error = 문법 오류
# runtime error = 실행 중 발생하는 오류


try:
    user_input = int(input("0: 피자, 1: 햄버거, 2: 샐러드, 3: 콜라 ==> "))
    order = menu[user_input]
except IndexError:
    print(f"메뉴에 없는 번호입니다. 0 ~ {len(menu) - 1} 내로 입력해주세요.")
except ValueError:
    print("숫자를 입력해주세요.")
else:
    print(f"{order}를 주문하셨습니다.")
finally:
    print("감사합니다.")