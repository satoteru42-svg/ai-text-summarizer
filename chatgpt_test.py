from openai import OpenAI
from dotenv import load_dotenv
import os

# .envファイルを読み込む
load_dotenv()

# 環境変数からAPIキーを取得
client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

# ユーザーの入力を受け取る
user_input = input("質問を入力してください：")

# ChatGPT APIに送信
response = client.chat.completions.create(
    model="gpt-3.5-turbo",
    messages=[
        {"role": "system", "content": "あなたは親切なアシスタントです。"},
        {"role": "user", "content": user_input}
    ]
)

# 結果を表示
answer = response.choices[0].message.content
print("\n--- ChatGPTの回答 ---")
print(answer)
