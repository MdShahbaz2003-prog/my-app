from google import genai

# 1. Apni chalne wali API Key yahan daalein
API_KEY = "AQ.Ab8RN6JUMTe33HDWXNc8EPSN1yns8CZ-h961Ux31FyXcxlh1Xw"
client = genai.Client(api_key=API_KEY)

# 2. Chat session start karna (Ye history manage karega)
# Humne yahan system_instruction bhi de diya hai taaki bot tameez se baat kare
chat = client.chats.create(
    model="gemini-2.5-flash",
    config={
        "system_instruction": "You are a helpful AI assistant. Answer friendly and concisely."
    }
)

print("🤖 AI Bot (with Memory): Active! Main ab purani baatein yaad rakh sakta hoon.")

while True:
    user_input = input("\nAap: ")
    if user_input.lower() == 'exit':
        print("🤖 AI Bot: Bye bye!")
        break
        
    try:
        # 3. model.generate_content ki jagah chat.send_message use karenge
        response = chat.send_message(user_input)
        print(f"🤖 AI Bot: {response.text}")
    except Exception as e:
        print(f"❌ Error aaya: {e}")