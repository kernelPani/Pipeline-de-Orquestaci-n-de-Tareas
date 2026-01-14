import enum
import threading
from typing import List, Optional

class TaskStatus(enum.Enum):
    PENDING = "PENDING"
    RUNNING = "RUNNING"
    COMPLETED = "COMPLETED"
    FAILED = "FAILED"

class Task:
    def __init__(self, name: str):
        self.name = name
        self.dependencies: List['Task'] = []
        self.status = TaskStatus.PENDING
        self.result = None
        self.error = None
        self._lock = threading.Lock()

    def add_dependency(self, task: 'Task'):
        if task not in self.dependencies:
            self.dependencies.append(task)

    def is_ready(self) -> bool:
        with self._lock:
            return all(dep.status == TaskStatus.COMPLETED for dep in self.dependencies)

    def run(self):
        """Method to be overridden by subclasses."""
        raise NotImplementedError("Subclasses must implement run()")

    def execute(self):
        with self._lock:
            if self.status != TaskStatus.PENDING:
                return
            self.status = TaskStatus.RUNNING
        
        print(f"[INFO] Starting task: {self.name}")
        try:
            self.result = self.run()
            with self._lock:
                self.status = TaskStatus.COMPLETED
            print(f"[SUCCESS] Task completed: {self.name}")
        except Exception as e:
            with self._lock:
                self.status = TaskStatus.FAILED
                self.error = e
            print(f"[ERROR] Task failed: {self.name} - {str(e)}")

    def __repr__(self):
        return f"Task({self.name}, status={self.status.value})"
