from fastapi import FastAPI, Response, status
from pydantic import BaseModel
import datetime
from ..common import dbutil

# 本体生成
app = FastAPI()


class accountbook(BaseModel):
    id: int = None
    date: datetime.date
    type: int
    breakdown: str = None
    amount: int = None

#年月検索
@app.get("/accountbooks/")
def find_all(date, response: Response):
    cnx = dbutil.connect()
    cursor = cnx.cursor(dictionary=True)
    #型チェック
    try:
        datetime.datetime.strptime(date, "%Y-%m")
    except ValueError:
        response.status_code = status.HTTP_400_BAD_REQUEST
        return {"Bad Request"}
    ndate = date + "-01"
    #sql実行
    sql = "SELECT id,date,CASE WHEN type = 1 THEN '収入' WHEN type = 2 THEN '支出' ELSE '不明' END AS type, breakdown,amount FROM accountbooks where date BETWEEN %s AND LAST_DAY(%s)"
    data = [ndate, ndate]
    cursor.execute(sql, data)
    #結果取得
    result = cursor.fetchall()

    return {"accountbooks": result}

#ID検索
@app.get("/accountbooks/{id}/")
def find_by_id(id: int):
    cnx = dbutil.connect()
    cursor = cnx.cursor(dictionary=True)
    #sql実行
    sql = "SELECT id,date,CASE WHEN type = 1 THEN '収入' WHEN type = 2 THEN '支出' ELSE '不明' END AS type, breakdown,amount FROM accountbooks where id=%s order by id"

    data = [id]

    cursor.execute(sql, data)
    #結果取得
    result = cursor.fetchall()

    return {"accountbooks": result}

#記録登録
@app.post("/accountbooks/", status_code=201)
def register(accountbook: accountbook):
    cnx = dbutil.connect()
    cursor = cnx.cursor(dictionary=True)
    #sql実行
    sql = "insert into accountbooks (date,type,breakdown,amount) values (%s,%s,%s,%s)"
    data = [
        accountbook.date,
        accountbook.type,
        accountbook.breakdown,
        accountbook.amount,
    ]

    cursor.execute(sql, data)
    cnx.commit()
    return {"Created"}


# 記録更新
@app.put("/accountbooks/{id}/", status_code=204)
def update(id: int, accountbook: accountbook, response: Response):
    #ID存在チェック
    if dbutil.is_accountbook_exsists(id):
        #sql実行
        sql = "update accountbooks set date=%s,type=%s,breakdown = %s,amount=%s where id = %s"
        data = [
            accountbook.date,
            accountbook.type,
            accountbook.breakdown,
            accountbook.amount,
            id,
        ]

        cnx = dbutil.connect()
        cursor = cnx.cursor(dictionary=True)
        cursor.execute(sql, data)
        cnx.commit()
        return
    else:
        response.status_code = status.HTTP_404_NOT_FOUND
        return {"Not Found"}

#記録削除
@app.delete("/accountbooks/", status_code=204)
def delete(id: int, response: Response):
    #ID存在チェック
    if dbutil.is_accountbook_exsists(id):
        #sql実行
        sql = "delete from accountbooks where id = %s"
        data = [id]

        cnx = dbutil.connect()
        cursor = cnx.cursor(dictionary=True)
        cursor.execute(sql, data)
        cnx.commit()
        return
    else:
        response.status_code = status.HTTP_404_NOT_FOUND
        return {"Not Found"}
