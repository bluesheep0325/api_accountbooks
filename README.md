# 家計簿管理アプリ

このプロジェクトは、FastAPIをバックエンドとして使用したシンプルな家計簿管理アプリケーションです。Webインターフェースとコマンドラインインターフェース（CLI）の両方を提供します。

## 目次
- [機能](#機能)
- [使用技術](#使用技術)
- [プロジェクト構造](#プロジェクト構造)
- [セットアップ](#セットアップ)
  - [1. データベースの準備](#1-データベースの準備)
  - [2. 仮想環境の作成と起動](#2-仮想環境の作成と起動)
  - [3. 依存関係のインストール](#3-依存関係のインストール)
  - [4. 環境変数の設定](#4-環境変数の設定)
- [アプリケーションの実行](#アプリケーションの実行)
  - [Webアプリケーション](#webアプリケーション)
  - [APIサーバー](#apiサーバー)
  - [CLIツール](#cliツール)

## 機能
- 月ごとの家計簿記録の検索
- 家計簿記録の新規登録
- 既存の家計簿記録の更新
- 家計簿記録の削除

## 使用技術
- **バックエンド**: Python 3.x, FastAPI
- **データベース**: MySQL
- **テンプレートエンジン**: Jinja2
- **環境変数管理**: python-dotenv

## プロジェクト構造
```
.
├── src/
│   ├── api/          # APIサーバーのコード (dbaccess.py)
│   ├── web/          # Webアプリケーションのコード (webapp.py)
│   ├── cli/          # コマンドラインインターフェースのコード (menu.py, myapi_db.py)
│   └── common/       # 共通ユーティリティ (dbutil.py, inpututil.py)
├── static/           # CSSなどの静的ファイル
├── templates/        # HTMLテンプレートファイル
├── .env.example      # 環境変数のサンプル (実際の .env は .gitignore で除外)
├── accountbook.sql   # データベーススキーマ定義
├── requirements.txt  # Pythonの依存関係リスト
└── README.md         # この説明ファイル
```

## セットアップ

### 1. データベースの準備
MySQLサーバーが動作していることを確認し、`accountbook.sql`ファイルを使用してデータベースとテーブルを作成します。

```bash
# MySQLクライアントにログイン
mysql -u your_username -p

# データベースを作成
CREATE DATABASE accountbook;

# 作成したデータベースに切り替え
USE accountbook;

# テーブルを作成
SOURCE accountbook.sql;

# MySQLクライアントを終了
EXIT;
```
`your_username`と`your_password`はご自身のMySQLユーザー名とパスワードに置き換えてください。

### 2. 仮想環境の作成と起動
プロジェクトの依存関係を分離するために、仮想環境の使用を強く推奨します。

```bash
# 仮想環境を作成
python -m venv env

# 仮想環境をアクティベート
# macOS/Linuxの場合
source env/bin/activate
# Windowsの場合
.\env\Scripts\activate
```

### 3. 依存関係のインストール
仮想環境がアクティベートされたら、必要なPythonライブラリをインストールします。

```bash
pip install -r requirements.txt
```

### 4. 環境変数の設定
データベース接続情報を設定するために、`.env`ファイルを作成します。

`root`ディレクトリに`.env`という名前のファイルを作成し、以下の内容を記述してください。

```
DB_HOST=localhost
DB_USER=root
DB_PASSWORD=password
DB_DATABASE=accountbook
```
※ `DB_PASSWORD`やその他の項目は、ご自身のMySQL設定に合わせて変更してください。

## アプリケーションの実行

仮想環境がアクティベートされていることを確認し、プロジェクトのルートディレクトリで以下のコマンドを実行します。

### Webアプリケーション
FastAPIのWebアプリケーションを起動し、ブラウザからアクセスできるようにします。
```bash
uvicorn src.web.webapp:app --reload
```
通常、`http://127.0.0.1:8000/accountbooks/`でアクセスできるようになります。

### APIサーバー
家計簿データのCRUD操作を提供するAPIサーバーを起動します。
```bash
uvicorn src.api.dbaccess:app --reload
```
APIドキュメントは通常 `http://127.0.0.1:8000/docs` （FastAPIのデフォルト）で確認できますが、このプロジェクトではWebとAPIでポートが衝突しないように注意してください。両方を同時に実行する場合は、片方のポートを変更する必要があります。

### CLIツール
コマンドラインから家計簿操作を行うツールを実行します。
```bash
python -m src.cli.menu
```
このCLIツールは、裏側でAPIサーバー（`src.api.dbaccess`）に対してHTTPリクエストを発行します。そのため、CLIツールを使用する際には**APIサーバーが起動している必要があります。**
