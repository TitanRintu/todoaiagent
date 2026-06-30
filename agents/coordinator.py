from agents.task_agent import TaskAgent
from agents.planner_agent import PlannerAgent

class Coordinator:

    def __init__(self):
        self.task_agent = TaskAgent()
        self.planner_agent = PlannerAgent()

    def add_task(self, title):
        return self.task_agent.add_task(title)
    
    #List all takss
    def list_tasks(self):
        return self.task_agent.list_tasks()
    # Complete a task by ID
    def complete_task(self, task_id):
        self.task_agent.complete_task(task_id)
    
    # recommend next tasks based on current tasks
    def recommend_next_tasks(self):
        return self.planner_agent.recommend_next_tasks()
    