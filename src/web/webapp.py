from fastapi import FastAPI, Request, Form
from fastapi.responses import HTMLResponse
from fastapi.templating import Jinja2Templates
from fastapi.staticfiles import StaticFiles
import datetime
from ..common import dbutil

app = FastAPI()
templates = Jinja2Templates(directory="../../templates")
app.mount("/static", StaticFiles(directory="../../static"), name="static")


# Index
@app.get("/accountbooks/", response_class=HTMLResponse)
def index(request: Request):
    # HTMLファイルを返す
    return templates.TemplateResponse("index.html", {"request": request})


# 年月検索
@app.get("/accountbooks/find_by_month/", response_class=HTMLResponse)
def find_by_month(request: Request):
    # HTMLファイルを返す
    return templates.TemplateResponse("find_by_month.html", {"request": request})


@app.post("/accountbooks/find_by_month/", response_class=HTMLResponse)
def find_by_month(request: Request, month: str = Form(...)):
    # YYYY-MM形式を月初の日に変える
    ndate = month + "-01"
    cnx = dbutil.connect()
    cursor = cnx.cursor(dictionary=True)
    # sqlの実行　結果取得
    sql = "SELECT id, date, CASE WHEN type = 1 THEN '収入' WHEN type = 2 THEN '支出' ELSE '不明' END AS type, breakdown, amount FROM accountbooks WHERE date BETWEEN %s AND LAST_DAY(%s)"
    data = [ndate, ndate]
    cursor.execute(sql, data)
    result = cursor.fetchall()
    # 取得結果のチェック
    if len(result) < 1:
        # エラーメッセージを渡してHTMLファイルを返す
        return templates.TemplateResponse(
            "find_by_month.html",
            {"request": request, "error": "その年月の記録は存在しません"},
        )
    # 結果を渡してHTMLファイルを返す
    return templates.TemplateResponse(
        "find_by_month.html", {"request": request, "results": result}
    )


# 記録登録
@app.get("/accountbooks/create_accountbook/", response_class=HTMLResponse)
def create_accountbook(request: Request):
    # HTMLファイルを返す
    return templates.TemplateResponse("create_accountbook.html", {"request": request})


@app.post("/accountbooks/create_accountbook/", response_class=HTMLResponse)
def create_accountbook(
    request: Request,
    date: datetime.date = Form(...),
    type: int = Form(...),
    breakdown: str = Form(...),
    amount: int = Form(...),
):
    cnx = dbutil.connect()
    cursor = cnx.cursor(dictionary=True)
    # sql実行　記録を登録
    sql = "insert into accountbooks (date,type,breakdown,amount) values (%s,%s,%s,%s)"
    data = [
        date,
        type,
        breakdown,
        amount,
    ]

    cursor.execute(sql, data)
    cnx.commit()
    # 完了メッセージを渡してHTMLファイルを返す
    return templates.TemplateResponse(
        "create_accountbook.html", {"request": request, "success": "登録が完了しました"}
    )


# 記録更新
@app.get("/accountbooks/update_accountbook/", response_class=HTMLResponse)
def update_accountbook(request: Request):
    cnx = dbutil.connect()
    cursor = cnx.cursor(dictionary=True)
    # 現在存在するIDを取得
    sql = "select id from accountbooks"
    cursor.execute(sql)
    ids = cursor.fetchall()
    # IDを渡してHTMLファイルを返す
    return templates.TemplateResponse(
        "update_accountbook.html", {"request": request, "ids": ids}
    )


@app.post("/accountbooks/update_accountbook/", response_class=HTMLResponse)
def update_accountbook(
    request: Request,
    id: int = Form(...),
    date: datetime.date = Form(...),
    type: int = Form(...),
    breakdown: str = Form(...),
    amount: int = Form(...),
):
    # sql実行　記録を更新
    sql = (
        "update accountbooks set date=%s,type=%s,breakdown = %s,amount=%s where id = %s"
    )
    data = [
        date,
        type,
        breakdown,
        amount,
        id,
    ]

    cnx = dbutil.connect()
    cursor = cnx.cursor(dictionary=True)
    cursor.execute(sql, data)
    cnx.commit()
    # 再度現在存在するIDを取得
    sql2 = "select id from accountbooks"
    cursor.execute(sql2)
    ids = cursor.fetchall()
    # IDと完了メッセージを渡してHTMLファイルを返す
    return templates.TemplateResponse(
        "update_accountbook.html",
        {"request": request, "success": "更新が完了しました", "ids": ids},
    )


# 記録削除
@app.get("/accountbooks/delete_accountbook/", response_class=HTMLResponse)
def delete_accountbook(request: Request):
    cnx = dbutil.connect()
    cursor = cnx.cursor(dictionary=True)
    # 現在存在するIDを取得
    sql = "select id from accountbooks"
    cursor.execute(sql)
    ids = cursor.fetchall()
    # IDを渡してHTMLファイルを返す
    return templates.TemplateResponse(
        "delete_accountbook.html", {"request": request, "ids": ids}
    )


@app.post("/accountbooks/delete_accountbook/", response_class=HTMLResponse)
def delete_accountbook(request: Request, id: int = Form(...)):
    # sql実行　記録を削除
    sql = "delete from accountbooks where id = %s"
    data = [id]

    cnx = dbutil.connect()
    cursor = cnx.cursor(dictionary=True)
    cursor.execute(sql, data)
    cnx.commit()
    # 再度現在存在するIDを取得
    sql2 = "select id from accountbooks"
    cursor.execute(sql2)
    ids = cursor.fetchall()
    # IDと完了メッセージを渡してHTMLファイルを返す
    return templates.TemplateResponse(
        "delete_accountbook.html",
        {"request": request, "success": "削除が完了しました", "ids": ids},
    )
