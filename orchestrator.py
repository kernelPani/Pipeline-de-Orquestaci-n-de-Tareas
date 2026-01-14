import time
from concurrent.futures import ThreadPoolExecutor
from typing import List, Set
from task import Task, TaskStatus

class Orchestrator:
    def __init__(self, tasks: List[Task], max_workers: int = 4):
        self.tasks = tasks
        self.max_workers = max_workers
        self.completed_tasks: Set[str] = set()

    def run_pipeline(self):
        print("--- Starting Pipeline Execution ---")
        start_time = time.time()

        with ThreadPoolExecutor(max_workers=self.max_workers) as executor:
            while len(self.completed_tasks) < len(self.tasks):
                # Find tasks that are PENDING and have all dependencies COMPLETED
                tasks_to_run = [
                    t for t in self.tasks 
                    if t.status == TaskStatus.PENDING and t.is_ready()
                ]

                if not tasks_to_run and any(t.status == TaskStatus.RUNNING for t in self.tasks):
                    # Busy wait/sleep until some running tasks finish
                    time.sleep(0.1)
                    continue
                
                if not tasks_to_run and any(t.status == TaskStatus.PENDING for t in self.tasks):
                    # This could mean a circular dependency or a blocked task
                    print("[CRITICAL] Deadlock detected or no tasks ready to run.")
                    break

                for task in tasks_to_run:
                    # Mark as running immediately to avoid double submission
                    with task._lock:
                        task.status = TaskStatus.RUNNING
                    executor.submit(self._execute_wrapper, task)

                # Small delay to prevent tight loop
                time.sleep(0.1)
                
                # Check for failed tasks to stop early if needed (optional)
                if any(t.status == TaskStatus.FAILED for t in self.tasks):
                    print("[WARNING] Pipeline has failed tasks. Continuing with others if possible...")

        end_time = time.time()
        print(f"--- Pipeline Finished in {end_time - start_time:.2f}s ---")
        self._print_summary()

    def _execute_wrapper(self, task: Task):
        # Reset to pending for the actual execute method to handle status change
        # Actually, let's refine the Task.execute to handle this better
        # Or just call a modified version. 
        # For now, Task.execute re-checks status.
        task.status = TaskStatus.PENDING 
        task.execute()
        if task.status == TaskStatus.COMPLETED:
            self.completed_tasks.add(task.name)

    def _print_summary(self):
        print("\nPipeline Summary:")
        for task in self.tasks:
            print(f"- {task.name}: {task.status.value}")
