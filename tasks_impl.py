import time
import random
from task import Task

class ExtractTask(Task):
    def run(self):
        print(f"[EXTRACT] Fetching data from source...")
        time.sleep(1 + random.random())
        return {"data": [1, 2, 3, 4, 5], "source": "API_ABC"}

class PythonTask(Task):
    def __init__(self, name: str, func):
        super().__init__(name)
        self.func = func

    def run(self):
        print(f"[PYTHON] Running custom logic for {self.name}...")
        time.sleep(1)
        return self.func()

class SQLTask(Task):
    def __init__(self, name: str, query: str):
        super().__init__(name)
        self.query = query

    def run(self):
        print(f"[SQL] Executing query: {self.query}")
        time.sleep(0.5)
        return "Query executed successfully"

class NotifyTask(Task):
    def __init__(self, name: str, message: str):
        super().__init__(name)
        self.message = message

    def run(self):
        print(f"[NOTIFY] Sending notification: {self.message}")
        time.sleep(0.2)
        return "Notification sent"
