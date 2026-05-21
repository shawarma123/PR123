import json
import os
from datetime import datetime

FILE_NAME = "tasks.json"


def load_tasks():
    if not os.path.exists(FILE_NAME):
        return []
    with open(FILE_NAME, "r", encoding="utf-8") as f:
        return json.load(f)


def save_tasks(tasks):
    with open(FILE_NAME, "w", encoding="utf-8") as f:
        json.dump(tasks, f, indent=4, ensure_ascii=False)


def add_task(tasks):
    title = input("Введите задачу: ")
    task = {
        "id": len(tasks) + 1,
        "title": title,
        "created_at": datetime.now().strftime("%Y-%m-%d %H:%M"),
        "done": False,
    }
    tasks.append(task)
    save_tasks(tasks)
    print("Задача добавлена")


def show_tasks(tasks):
    if not tasks:
        print("Список задач пуст")
        return

    for task in tasks:
        status = "✔" if task["done"] else "✘"
        print(f'{task["id"]}. [{status}] {task["title"]} ({task["created_at"]})')


def complete_task(tasks):
    task_id = int(input("Введите ID задачи: "))
    for task in tasks:
        if task["id"] == task_id:
            task["done"] = True
            save_tasks(tasks)
            print("Задача выполнена")
            return
    print("Задача не найдена")


def delete_task(tasks):
    task_id = int(input("Введите ID задачи: "))
    tasks[:] = [task for task in tasks if task["id"] != task_id]
    save_tasks(tasks)
    print("Задача удалена")


def clear_all_tasks(tasks):
    tasks.clear()
    save_tasks(tasks)
    print("Все задачи удалены")


def menu():
    tasks = load_tasks()
    while True:
        print("\n1. Показать задачи")
        print("2. Добавить задачу")
        print("3. Завершить задачу")
        print("4. Удалить задачу")
        print("5. Очистить все задачи")
        print("6. Выход")

        choice = input("Выберите действие: ")

        if choice == "1":
            show_tasks(tasks)
        elif choice == "2":
            add_task(tasks)
        elif choice == "3":
            complete_task(tasks)
        elif choice == "4":
            delete_task(tasks)
        elif choice == "5":
            clear_all_tasks(tasks)
        elif choice == "6":
            break
        else:
            print("Неверный ввод")


if __name__ == "__main__":
    menu()