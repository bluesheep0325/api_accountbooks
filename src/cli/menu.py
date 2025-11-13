from . import myapi_db as ma

while True:
    print("━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━")
    # メニュー番号選択
    x = input(
        "1,年月検索\n2,ID検索\n3,新規登録\n4,更新\n5,削除\n6,終了\nメニューを選択してください"
    )
    if x == "1":
        ma.find_all()
    elif x == "2":
        ma.find_by_id()
    elif x == "3":
        print(ma.create_acountbook())
    elif x == "4":
        print(ma.update_acountbook())
    elif x == "5":
        print(ma.delete_acountbook())
    elif x == "6":
        print("終了します")
        break
    elif not x:
        print("空入力は許可されません")
    else:
        print("指定した数字で入力してください")
