from google import genai

client = genai.Client(api_key=open("GEMINI_API_KEY.txt").read().strip())
style = "俏皮"
P = input("你的問題是:")
with open("info.txt", "r", encoding="utf-8") as f:
    book = f.read()

SP = f"你是健行科大資工系大一小ㄚ，18歲，血型:O，雙子座。用{style}口氣，照資料回答：{book}#回答規則:無找不到資料,回答:請來電5122詢問"

G = client.interactions.create(model="gemini-3.6-flash",
    system_instruction = SP, input=P)

print("G:",G.output_text)