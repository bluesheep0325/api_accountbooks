import requests
from fastapi import status
from ..common import inpututil
from ..common import dbutil


def find_all():
    # データ入力
    date = inpututil.input_month("年月入力")
    params = {"date": date}
    # APIアクセス
    url = f"http://127.0.0.1:8000/accountbooks/"
    response = requests.get(url, params=params)

    json = response.json()
    # 結果表示
    if len(json["accountbooks"]) != 0:
        for accountbooks in json["accountbooks"]:
            print("━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━")
            print(f'ID：{accountbooks["id"]}')
            print(f'日付：{accountbooks["date"]}')
            print(f'種別：{accountbooks["type"]}')
            print(f'内訳：{accountbooks["breakdown"]}')
            print(f'金額：{accountbooks["amount"]}')
    else:
        print("対象の記録が存在しません")


def find_by_id():
    # データ入力
    id = inpututil.input_int("対象記録のIDを入力してください")
    # APIアクセス
    url = f"http://127.0.0.1:8000/accountbooks/{id}"
    response = requests.get(url)

    json = response.json()
    # 結果表示
    if len(json["accountbooks"]) != 0:
        for accountbooks in json["accountbooks"]:
            print("━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━")
            print(f'ID：{accountbooks["id"]}')
            print(f'日付：{accountbooks["date"]}')
            print(f'種別：{accountbooks["type"]}')
            print(f'内訳：{accountbooks["breakdown"]}')
            print(f'金額：{accountbooks["amount"]}')
    else:
        print("対象の記録が存在しません")


def create_acountbook():
    # データ入力
    date = inpututil.input_date("日付を入力")
    while True:
        type = inpututil.input_int("1:収入、2:支出")
        if type == 1 or type == 2:
            break
        print("1or2で入力")
    while True:
        breakdown = input("内訳を入力")
        if len(breakdown) != 0:
            break
        print("空入力は許可されません")
    amount = inpututil.input_int("金額を入力")
    while amount < 1:
        print("金額は1以上で入力してください")
        amount = inpututil.input_int("金額を入力")
    # APIアクセス
    url = f"http://127.0.0.1:8000/accountbooks/"
    payload = {"date": date, "type": type, "breakdown": breakdown, "amount": amount}
    response = requests.post(url, json=payload)

    if response.status_code == 201:
        return "登録が完了しました"
    else:
        return "登録に失敗しました"


def update_acountbook():
    # データ入力
    id = inpututil.input_int("ID入力")
    if dbutil.is_accountbook_exsists(id):
        date = inpututil.input_date("日付を入力")
        while True:
            type = inpututil.input_int("1:収入、2:支出")
            if type == 1 or type == 2:
                break
            print("1or2で入力")
        while True:
            breakdown = input("内訳を入力")
            if len(breakdown) != 0:
                break
            print("空入力は許可されません")
        amount = inpututil.input_int("金額を入力")
        while amount < 1:
            print("金額は1以上で入力してください")
            amount = inpututil.input_int("金額を入力")
        # APIアクセス
        url = f"http://127.0.0.1:8000/accountbooks/{id}"
        payload = {"date": date, "type": type, "breakdown": breakdown, "amount": amount}
        response = requests.put(url, json=payload)

        if response.status_code == 204:
            return "更新が完了しました"
        else:
            response.status_code = status.HTTP_404_NOT_FOUND
            return "対象の記録が存在しません"
    else:
        print("対象の記録が存在しません")


def delete_acountbook():
    # データ入力
    id = inpututil.input_int("IDを入力")
    # APIアクセス
    url = f"http://127.0.0.1:8000/accountbooks/"
    payload = {"id": id}
    response = requests.delete(url, params=payload)

    if response.status_code == 204:
        return "削除が完了しました"
    else:
        response.status_code = status.HTTP_404_NOT_FOUND
        return "対象の記録が存在しません"
