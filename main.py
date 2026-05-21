1.	import json
2.	import os
3.	from datetime import datetime
4.	
5.	FILE_NAME = "tasks.json"
6.	
7.	
8.	def load_tasks():
9.	    if not os.path.exists(FILE_NAME):
10.	        return []
11.	    with open(FILE_NAME, "r", encoding="utf-8") as f:
12.	        return json.load(f)
13.	
14.	
15.	def save_tasks(tasks):
16.	    with open(FILE_NAME, "w", encoding="utf-8") as f:
17.	        json.dump(tasks, f, indent=4, ensure_ascii=False)
18.	
19.	
20.	def add_task(tasks):
21.	    title = input("Введите задачу: ")
22.	    task = {
23.	        "id": len(tasks) + 1,
24.	        "title": title,
25.	        "created_at": datetime.now().strftime("%Y-%m-%d %H:%M"),
26.	        "done": False
27.	    }
28.	    tasks.append(task)
29.	    save_tasks(tasks)
30.	    print("Задача добавлена")
31.	
32.	
33.	def show_tasks(tasks):
34.	    if not tasks:
35.	        print("Список задач пуст")
36.	        return
37.	
38.	    for task in tasks:
39.	        status = "✔" if task["done"] else "✘"
40.	        print(f'{task["id"]}. [{status}] {task["title"]} ({task["created_at"]})')
41.	
42.	
43.	def complete_task(tasks):
44.	    task_id = int(input("Введите ID задачи: "))
45.	    for task in tasks:
46.	        if task["id"] == task_id:
47.	            task["done"] = True
48.	            save_tasks(tasks)
49.	            print("Задача выполнена")
50.	            return
51.	    print("Задача не найдена")
52.	
53.	
54.	def delete_task(tasks):
55.	    task_id = int(input("Введите ID задачи: "))
56.	    tasks[:] = [task for task in tasks if task["id"] != task_id]
57.	    save_tasks(tasks)
58.	    print("Задача удалена")
59.	
60.	
61.	def menu():
62.	    tasks = load_tasks()
63.	
64.	    while True:
65.	        print("\n1. Показать задачи")
66.	        print("2. Добавить задачу")
67.	        print("3. Завершить задачу")
68.	        print("4. Удалить задачу")
69.	        print("5. Выход")
70.	
71.	        choice = input("Выберите действие: ")
72.	
73.	        if choice == "1":
74.	            show_tasks(tasks)
75.	        elif choice == "2":
76.	            add_task(tasks)
77.	        elif choice == "3":
78.	            complete_task(tasks)
79.	        elif choice == "4":
80.	            delete_task(tasks)
81.	        elif choice == "5":
82.	            break
83.	        else:
84.	            print("Неверный ввод")
85.	
86.	
87.	if __name__ == "__main__":
88.	    menu()
