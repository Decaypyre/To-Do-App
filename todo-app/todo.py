#!/usr/bin/env python3
import json, os, argparse

TODO_FILE = os.path.join(os.path.dirname(__file__), "todo.json")

def load_tasks():
    if os.path.exists(TODO_FILE):
        with open(TODO_FILE, "r") as f:
            return json.load(f)
    return []

def save_tasks(tasks):
    with open(TODO_FILE, "w") as f:
        json.dump(tasks, f, indent=2)

def list_tasks():
    tasks = load_tasks()
    if not tasks:
        print("No tasks.")
        return
    for i, t in enumerate(tasks, 1):
        mark = "✓" if t.get("done") else " "
        print(f"{i}. [{mark}] {t['task']}")

def add_task(text):
    tasks = load_tasks()
    tasks.append({"task": text, "done": False})
    save_tasks(tasks)
    print("Added:", text)

def mark_done(idx):
    tasks = load_tasks()
    try:
        tasks[idx-1]["done"] = True
        save_tasks(tasks)
        print("Marked done:", tasks[idx-1]["task"])
    except IndexError:
        print("Invalid task number")

def remove_task(idx):
    tasks = load_tasks()
    try:
        item = tasks.pop(idx-1)
        save_tasks(tasks)
        print("Removed:", item["task"])
    except IndexError:
        print("Invalid task number")

def clear_all():
    save_tasks([])
    print("Cleared all tasks.")

def main():
    parser = argparse.ArgumentParser(prog="todo")
    sub = parser.add_subparsers(dest="cmd")
    sub.add_parser("list")
    addp = sub.add_parser("add"); addp.add_argument("text", nargs="+")
    donep = sub.add_parser("done"); donep.add_argument("num", type=int)
    removep = sub.add_parser("remove"); removep.add_argument("num", type=int)
    sub.add_parser("clear")
    args = parser.parse_args()

    if args.cmd is None or args.cmd == "list":
        list_tasks()
    elif args.cmd == "add":
        add_task(" ".join(args.text))
    elif args.cmd == "done":
        mark_done(args.num)
    elif args.cmd == "remove":
        remove_task(args.num)
    elif args.cmd == "clear":
        clear_all()

if __name__ == "__main__":
    main()
