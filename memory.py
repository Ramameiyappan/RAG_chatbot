def init_memory():
    return [
        {"role": "system", "content": "You are an NLP expert assistant."}
    ]

def add_user_message(memory, message):
    memory.append({"role": "user", "content": message})

def add_bot_message(memory, message):
    memory.append({"role": "assistant", "content": message})

def get_recent_memory(memory, limit=6):
    return memory[-limit:]