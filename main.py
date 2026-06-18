import brain

print("--- ИИ Бот запущен ---")
while True:
    text = input("\nТы: ")
    if text.lower() in ["выход", "exit"]: break
    print("ИИ: ", brain.get_response(text))

