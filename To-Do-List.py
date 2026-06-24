class OperationException(Exception):
    def __init__(self, message):
        self.message= message
        super().__init__(message)

class TaskManager:
    def __init__(self):
        self.users = []

    def add_user(self, user):
        if self.get_user(user.name) is None:
            self.users.append(user)
            return
        raise OperationException(f"User {user.name} already exists! ")

    def remove_user(self, user):
        self.users.remove(user)

    def get_user(self, name):
        for user in self.users:
            if user.name == name:
                return user
        return None

class User:
    def __init__(self, name):
        self.name = name
        self.tasks = []

    def add_task(self, task):
        self.tasks.append(task)

    def remove_task(self, task):
        self.tasks.remove(task)

    def show_tasks(self):
        print(f"\n{self.name}'s tasks:")
        print("-" * 50)
        for task in self.tasks:
            state = "Completed" if task.status else "Pending"
            if state == "Completed":
                print(f"{self.name} - status : {state}")
                continue

            print(f"{task.name} - State: {state} - Due: {task.due}")
        print("-" * 50)

    def get_task(self, task_name):
        for task in self.tasks:
            if task.name == task_name:
                return task
        return None

class Task:
    def __init__(self, name, due):
        self.name = name
        self.status = False
        self.due = due

    def mark_complete(self):
        self.status = True

    def change_date(self, new_date):
        self.due = new_date

def get_user_name():
    return input("Enter Username: ")

def get_task_name():
    return input("Enter task name: ")

app = TaskManager()

while True:
    try:
        operation = input("""What do you want to do?
-------------------------------------------------------
- Add user type: Add User
- Add task type: Add Task
- Remove task type: Remove Task
- Update task deadline type: Update date
- Complete task type: Complete task
- Show all tasks type: Show tasks
- To exit : 0
-------------------------------------------------------
""").lower()
        if operation not in ("add user",
                             "add task",
                             "remove task",
                             "update date",
                             "complete task",
                             "show tasks",
                             "0"):
            raise OperationException("Wrong operation please select one of the operation listed above.")
    except OperationException as e:
        print(e)
        continue


    if operation == "add user":
        name = get_user_name()
        try:
            app.add_user(User(name))
            print(f"\nUser [{name}] has been added.\n")
        except OperationException as e:
            print(e)

    elif operation == "add task":
        name = get_user_name()
        user = app.get_user(name)
        if user is None:
            answer = input("User do not exist want to add a new User? [y/n]: ").lower()
            if answer == "y":
                app.add_user(User(name))
                user = app.get_user(name)
                print(f"User {name} has been created.")
            elif answer == "n":
                print("Task canceled.")
                continue

            else:
                print("Not sure what to do.")
                continue

        task = get_task_name()
        due = input("Enter due date: dd/mm/yyyy: ")

        user.add_task(Task(task, due))
        print(f"\n[{user.name}] added [{task}] with a deadline [{due}].\n")

    elif operation == "remove task":
        name = get_user_name()
        user = app.get_user(name)

        if user is None:
            print("User not found.")
            continue
        task_name = get_task_name()
        task = user.get_task(task_name)

        if task is not None:
            user.remove_task(task)
            print(f"{task.name} has been removed.")

        else:
            print("Task not found.")
            continue


    elif operation == "update date":
        name = get_user_name()
        user = app.get_user(name)
        if user is None:
            print("There's no user with that name.")
            continue

        task_name = get_task_name()
        task = user.get_task(task_name)
        if task is not None:
            new_date = input("Enter new date in the form of dd/mm/yyyy: ")
            task.change_date(new_date)
            print(f"{task.name} deadline changed to {task.due}.")
            continue

        print("Task not found.")

    elif operation == "complete task":
        name = get_user_name()
        user = app.get_user(name)
        if user is None:
            print("There's no user with that name.")
            continue
        task_name = get_task_name()
        task = user.get_task(task_name)

        if task is not None:
            task.mark_complete()
            print(f"{task.name} has been completed.")
            continue
        print(f"Task [{task_name}] not found.")

    elif operation == "show tasks":
        name = get_user_name()
        user = app.get_user(name)
        if user is None:
            print("There's no user with that name.")
            continue
        user.show_tasks()

    else:
        print("Thank you for your time.")
        break

