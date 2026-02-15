from openai import OpenAI
from dotenv import load_dotenv
import os

# .envファイルを読み込む
load_dotenv()

# 環境変数からAPIキーを取得
client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

# input.txtを読み込む
with open("input.txt", "r", encoding="utf-8") as f:
    text = f.read()

# ChatGPT APIで要約する
response = client.chat.completions.create(
    model="gpt-3.5-turbo",
    messages=[
        {"role": "system", "content": "あなたは優秀な文章要約アシスタントです。"},
        {"role": "user", "content": f"以下の文章を3行以内で要約してください。\n\n{text}"}
    ]
)

# 結果を取り出して表示
summary = response.choices[0].message.content
print("--- 要約結果 ---")
print(summary)

# output.txtに保存する
with open("output.txt", "w", encoding="utf-8") as f:
    f.write(summary)

print("output.txtに保存しました！")