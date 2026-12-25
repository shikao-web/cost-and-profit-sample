# 原価計算システム（学習用）
こちらは、原価計算の学習用に開発したサンプルアプリケーションです。原価計算の内容を理解するために、簡単な原価計算のシステムを構築しました。レポートは以下のリンクを参照してください。

[レポート（Markdown）](./docs/report.md)
[レポート（PDF）](./docs/report.pdf)


## 1. 環境構築手順（Windows | PowerShell）
1. 適当なディレクトリで以下のコマンドを実行する。
```bash
git clone https://github.com/shikao-web/cost-and-profit-sample
cd ./cost-and-profit-sample
```

2. 以下のコマンドで仮想環境を作成する
```bash
py -3.12 -m venv .venv
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser
.\.venv\Scripts\activate.ps1
```
3. 以下のコマンドを実行し、必要なライブラリをインストールする
```bash
python -m pip install --upgrade pip
pip install -r requirements.txt
```
4. hello.pyを実行して動作確認する


## 2. 環境構築手順（Ubuntu）
1. 適当なディレクトリで以下のコマンドを実行する。
```bash
git clone https://github.com/shikao-web/cost-and-profit-sample
cd ./cost-and-profit-sample
```

2. 以下のコマンドで仮想環境を作成する
```bash
python3.12 -m venv .venv
source ./.venv/bin/activate
```
3. 以下のコマンドを実行し、必要なライブラリをインストールする
```bash
python -m pip install --upgrade pip
pip install -r requirements.txt
```
4. hello.pyを実行して動作確認する


## 3. アプリケーションの起動
1. 以下のコマンドを実行する
```bash
python src/app.py
```

2. ブラウザで指定されたURLを開く
