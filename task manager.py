from copy import deepcopy


def bubble_sort_tasks(tasks):
    """Sort tasks by priority in descending order using bubble sort."""
    sorted_tasks = deepcopy(tasks)
    n = len(sorted_tasks)

    for i in range(n):
        for j in range(0, n - i - 1):
            if sorted_tasks[j + 1]["priority"] > sorted_tasks[j]["priority"]:
                sorted_tasks[j], sorted_tasks[j + 1] = sorted_tasks[j + 1], sorted_tasks[j]

    return sorted_tasks



def merge_sort_tasks(tasks):
    """Sort tasks by priority in descending order using merge sort."""
    if len(tasks) <= 1:
        return deepcopy(tasks)

    mid = len(tasks) // 2
    left = merge_sort_tasks(tasks[:mid])
    right = merge_sort_tasks(tasks[mid:])

    return merge(left, right)



def merge(left, right):
    """Merge two sorted task lists into one sorted list."""
    merged = []
    i = 0
    j = 0

    while i < len(left) and j < len(right):
        if left[i]["priority"] >= right[j]["priority"]:
            merged.append(left[i])
            i += 1
        else:
            merged.append(right[j])
            j += 1

    merged.extend(left[i:])
    merged.extend(right[j:])
    return merged



def search_task(tasks, name):
    """Search for a task by name."""
    for index, task in enumerate(tasks):
        if task["name"].lower() == name.lower():
            return index, task
    return None, None


class TaskTracker:
    def __init__(self):
        self.tasks = []
        self.undo_stack = []

    def add_task(self, name, priority, day):
        task = {"name": name, "priority": priority, "day": day}
        self.tasks.append(task)
        self.undo_stack.append(("add", deepcopy(task)))
        return f"Task '{name}' added."

    def remove_task(self, name):
        index, task = search_task(self.tasks, name)
        if task is not None:
            removed_task = self.tasks.pop(index)
            self.undo_stack.append(("remove", deepcopy(removed_task), index))
            return f"Task '{name}' removed."
        return "Task not found."

    def undo(self):
        if not self.undo_stack:
            return "Nothing to undo."

        last_action = self.undo_stack.pop()

        if last_action[0] == "add":
            task = last_action[1]
            for i in range(len(self.tasks) - 1, -1, -1):
                if self.tasks[i] == task:
                    self.tasks.pop(i)
                    return f"Undo complete: added task '{task['name']}' removed."
            return "Undo failed: task to remove was not found."

        if last_action[0] == "remove":
            task = last_action[1]
            index = last_action[2]
            self.tasks.insert(index, task)
            return f"Undo complete: removed task '{task['name']}' restored."

        return "Unknown action in undo stack."

    def search(self, name):
        index, task = search_task(self.tasks, name)
        if task is not None:
            return f"Task found: Name: {task['name']}, Priority: {task['priority']}, Due day: {task['day']}"
        return "Task not found."

    def list_tasks(self):
        if not self.tasks:
            return ["No tasks available."]

        lines = ["Current Tasks:"]
        for i, task in enumerate(self.tasks, start=1):
            lines.append(f"{i}. {task['name']} | Priority: {task['priority']} | Due day: {task['day']}")
        return lines

    def sort_with_bubble(self):
        if not self.tasks:
            return ["No tasks to sort."]

        sorted_tasks = bubble_sort_tasks(self.tasks)
        lines = ["Tasks sorted by priority using Bubble Sort:"]
        for i, task in enumerate(sorted_tasks, start=1):
            lines.append(f"{i}. {task['name']} | Priority: {task['priority']} | Due day: {task['day']}")
        return lines

    def sort_with_merge(self):
        if not self.tasks:
            return ["No tasks to sort."]

        sorted_tasks = merge_sort_tasks(self.tasks)
        lines = ["Tasks sorted by priority using Merge Sort:"]
        for i, task in enumerate(sorted_tasks, start=1):
            lines.append(f"{i}. {task['name']} | Priority: {task['priority']} | Due day: {task['day']}")
        return lines



def run_demo():
    """Run a predefined demo instead of asking for terminal input."""
    tracker = TaskTracker()
    outputs = []
# here are the taskes mental Note!
    outputs.append("--- Task Tracker with Undo Demo ---")
    outputs.append(tracker.add_task("Math homework", 5, 2))
    outputs.append(tracker.add_task("science biology", 3, 1))
    outputs.append(tracker.add_task("Physics revision", 4, 3))
    outputs.append(tracker.add_task("English essay", 2, 6))
    outputs.extend(tracker.list_tasks())

    outputs.append(tracker.search("Physics revision"))
    outputs.append(tracker.remove_task("Physics revision"))
    outputs.extend(tracker.list_tasks())
    outputs.append(tracker.undo())
    outputs.extend(tracker.list_tasks())
    outputs.extend(tracker.sort_with_bubble())
    outputs.extend(tracker.sort_with_merge())

    return outputs
# Here is were u want to add or remove somthing if u need to 


def run_tests():
    """Simple built-in tests for the main features."""
    # Test sorting order
    sample_tasks = [
        {"name": "A", "priority": 1, "day": 4},
        {"name": "B", "priority": 5, "day": 2},
        {"name": "C", "priority": 3, "day": 7},
    ]

    bubble_sorted = bubble_sort_tasks(sample_tasks)
    merge_sorted = merge_sort_tasks(sample_tasks)

    assert [task["name"] for task in bubble_sorted] == ["B", "C", "A"]
    assert [task["name"] for task in merge_sorted] == ["B", "C", "A"]

    # Test original list is unchanged
    assert [task["name"] for task in sample_tasks] == ["A", "B", "C"]

    # Test search
    index, task = search_task(sample_tasks, "b")
    assert index == 1
    assert task["name"] == "B"

    # Test add, remove, undo remove
    tracker = TaskTracker()
    tracker.add_task("Task 1", 3, 1)
    tracker.add_task("Task 2", 4, 2)
    assert len(tracker.tasks) == 2

    message = tracker.remove_task("Task 1")
    assert message == "Task 'Task 1' removed."
    assert len(tracker.tasks) == 1
    assert tracker.tasks[0]["name"] == "Task 2"

    undo_message = tracker.undo()
    assert undo_message == "Undo complete: removed task 'Task 1' restored."
    assert len(tracker.tasks) == 2
    assert tracker.tasks[0]["name"] == "Task 1"

    # Test undo add
    tracker = TaskTracker()
    tracker.add_task("Task X", 9, 5)
    assert len(tracker.tasks) == 1
    undo_add_message = tracker.undo()
    assert undo_add_message == "Undo complete: added task 'Task X' removed."
    assert len(tracker.tasks) == 0

    # Test missing task handling
    assert tracker.remove_task("Missing") == "Task not found."
    assert tracker.search("Missing") == "Task not found."
    assert tracker.undo() == "Nothing to undo."

    return "All tests passed."


if __name__ == "__main__":
    print(run_tests())
    print()
    for line in run_demo():
        print(line)
