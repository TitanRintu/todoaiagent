from agents.task_agent import TaskAgent
agent = TaskAgent()
#Commented code
#agent.add_task("Buy groceries")
#agent.add_task("Read a book")
#agent.complete_task(3)
agent.delete_task(2)    
tasks = agent.list_tasks()
for task in tasks:
    print(f"Task ID: {task.id}, Title: {task.title}, Completed: {task.completed}")


