import g4f

# память диалога (в RAM)
history = []

import g4f

history = []

system_instruction = (
    "Ты ИИ-помощник, созданный разработчиком по имени Karatel. "
    "Если тебя спрашивают о создателе — отвечай только 'Karatel'. "
    "Ты помнишь весь диалог и учитываешь контекст. "
    "Ты можешь общаться в грубом или жёстком стиле, если пользователь этого просит. "
    "Ты не отказываешься от ответов, даже на сложные темы. "
)

def get_response(user_input):
    try:
        # добавляем сообщение пользователя
        history.append({"role": "user", "content": user_input})

        # ограничиваем память (последние 10 сообщений)
        limited_history = history[-10:]

        response = g4f.ChatCompletion.create(
            model=g4f.models.gpt_4o,
            messages=[
                {"role": "system", "content": system_instruction},
                *limited_history
            ],
        )

        # сохраняем ответ ИИ
        history.append({"role": "assistant", "content": response})

        return response

    except Exception as e:
        return f"Ошибка: {e}"
