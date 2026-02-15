# AI テキスト要約ツール

ChatGPT APIを使ってテキストファイルを自動要約するPythonツールです。

## 機能
- テキストファイル（input.txt）を読み込む
- ChatGPT APIで3行以内に要約する
- 結果をファイル（output.txt）に保存する

## 使い方
1. `input.txt`に要約したいテキストを入力する
2. `python3 summarize.py`を実行する
3. `output.txt`に要約結果が保存される

## 使用技術
- Python 3.11
- OpenAI API（gpt-3.5-turbo）
- python-dotenv
