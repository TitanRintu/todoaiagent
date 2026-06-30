from storage import TodoStorage

storage = TodoStorage()

storage.add("Learn AI Agents")
storage.add("Watch OpenAI videos")

print(storage.get_all())

storage.complete(1)

print(storage.get_all())