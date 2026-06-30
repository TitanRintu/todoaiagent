from storage import TodoStorage


class TaskAgent:

    def __init__(self):
        self.storage = TodoStorage()

    def add_task(self, title):
        return self.storage.add(title)

    def list_tasks(self):
        return self.storage.get_all()

    def complete_task(self, task_id):
        self.storage.complete(task_id)

    def delete_task(self, task_id):
        self.storage.delete(task_id)