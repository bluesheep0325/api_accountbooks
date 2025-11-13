import mysql.connector
import os
from dotenv import load_dotenv

# .envファイルから環境変数を読み込む
load_dotenv()

def connect():
    cnx = mysql.connector.connect(
        host=os.getenv("DB_HOST", "localhost"),
        user=os.getenv("DB_USER", "root"),
        password=os.getenv("DB_PASSWORD", "password"),
        database=os.getenv("DB_DATABASE", "accountbook"),  # データベース名は接続先に合わせて変える
    )
    # コネクションが切れたときに再接続
    cnx.ping(reconnect=True)

    return cnx


def is_accountbook_exsists(id):
    cnx = connect()
    cursor = cnx.cursor(dictionary=True)

    sql = "select * from accountbooks where id=%s order by id"

    data = [id]

    cursor.execute(sql, data)

    result = cursor.fetchone()

    return result != None
