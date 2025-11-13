import datetime


def input_int(prompt):
    while True:
        print(prompt)
        user_input = input().strip()
        if len(user_input) != 0:
            if not user_input.replace(".", "").isdigit():
                print("error 数字で入力してください")
                continue
            break
        else:
            print("空入力は許可されません")

    return int(user_input)


def input_date(prompt):
    while True:
        print(prompt)
        user_input = input()
        if len(user_input) != 0:
            try:
                datetime.datetime.strptime(user_input, "%Y-%m-%d")
            except ValueError:
                print("error 日付(YYYY-MM-dd)で入力してください")
                continue
            break
        else:
            print("空入力は許可されません")

    return user_input


def input_month(prompt):
    while True:
        print(prompt)
        user_input = input()
        if len(user_input) != 0:
            try:
                datetime.datetime.strptime(user_input, "%Y-%m")
            except ValueError:
                print("error 年月(YYYY-MM)で入力してください")
                continue
            break
        else:
            print("許可されません")
    return user_input
