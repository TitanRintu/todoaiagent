import json
import os

from models import Todo

class TodoStorage:

    def __init__(self, filename="todo.json"):
        self.filename = filename

        if not os.path.exists(filename):
            with open(filename, "w") as file:
                json.dump([], file)
    def load(self):

        with open(self.filename, "r") as file:
            data = json.load(file)

        return [Todo(**item) for item in data]               
    
    def save(self, todos):

        with open(self.filename, "w") as file:
            json.dump(
                [todo.to_dict() for todo in todos],
                file,
                indent=4
            )
    
    def add(self, title):

        todos = self.load()

        next_id = 1

        if todos:
            next_id = max(todo.id for todo in todos) + 1

        todo = Todo(
            id=next_id,
            title=title
        )

        todos.append(todo)

        self.save(todos)

        return todo
    
    def get_all(self):

        return self.load()
    
    
    def complete(self, todo_id):

        todos = self.load()

        for todo in todos:

            if todo.id == todo_id:
                todo.completed = True
                break

        self.save(todos)
    
    def delete(self, todo_id):

        todos = self.load()

        todos = [
            todo
            for todo in todos
            if todo.id != todo_id
        ]

        self.save(todos)
