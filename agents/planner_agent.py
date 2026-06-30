from openai import OpenAI

from config import OPENAI_API_KEY, MODEL
from storage import TodoStorage

class PlannerAgent:
    
    def __init__(self):
        self.client = OpenAI(api_key=OPENAI_API_KEY)
        self.storage = TodoStorage()

    def recommend_next_tasks(self):
        todos = self.storage.get_all()

        if not todos:
            return "No tasks available to recommend."
        
        
        task_list = "\n".join(
            [
                f"- {todo.title} (Completed: {todo.completed})"
                for todo in todos
            ]
        )

        prompt = f"""
                You are an expert productivity coach.

                Below is my todo list.

                {task_list}

                Recommend ONE task I should do next.

                Explain your reasoning in 2-3 sentences.
                """
        response = self.client.responses.create(
            model=MODEL,
            input=prompt    
        )
        return response.output_text
    