import numpy as np


class TodoList:
    """A very small in-memory to-do list."""

    def __init__(self):
        self._tasks = {}
        self._next_id = 1

    def add_task(self, title):
        if not title or not title.strip():
            raise ValueError("Task title must not be empty")
        task_id = self._next_id
        self._tasks[task_id] = {"title": title.strip(), "done": False}
        self._next_id += 1
        return task_id

    def complete_task(self, task_id):
        if task_id not in self._tasks:
            raise KeyError(task_id)
        self._tasks[task_id]["done"] = True

    def list_tasks(self, only_open=False):
        return [
            (task_id, task["title"])
            for task_id, task in self._tasks.items()
            if not (only_open and task["done"])
        ]

    def completion_rate(self):
        if not self._tasks:
            return 0.0
        done = np.array([task["done"] for task in self._tasks.values()], dtype=float)
        return float(done.mean())
