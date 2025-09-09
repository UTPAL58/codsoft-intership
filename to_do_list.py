import json, os

FILE = "tasks.json"

def load(): return json.load(open(FILE)) if os.path.exists(FILE) else []

def save(tasks): json.dump(tasks, open(FILE, "w"), indent=2)

def show(tasks):
    for i, t in enumerate(tasks, 1):
        print(f"{i}. [{'✓' if t['done'] else ' '}] {t['task']}")

def add(tasks):
    tasks.append({"task": input("Task: "), "done": False})
    save(tasks)

def mark_done(tasks):
    show(tasks)
    n = int(input("Mark done #: "))
    tasks[n-1]["done"] = True
    save(tasks)

def delete(tasks):
    show(tasks)
    n = int(input("Delete #: "))
    tasks.pop(n-1)
    save(tasks)

def main():
    tasks = load()
    while True:
        print("\n1.View 2.Add 3.Done 4.Delete 5.Exit")
        c = input("Choose: ")
        if c == "1": show(tasks)
        elif c == "2": add(tasks)
        elif c == "3": mark_done(tasks)
        elif c == "4": delete(tasks)
        elif c == "5": break

main()