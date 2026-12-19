import json
to_do_list = []
data = {}

print("Welcome to the To-Do List App!\nplease enter your tasks below:")
to_do_list = input("Enter your tasks separated by commas: ").split(",")


print("\nYour To-Do List:")
for i, task in enumerate(to_do_list):
    print(f"{i + 1}. {task.strip()}")


additional_task = input(
    "\nWould you like to add another task? (yes/no): ").strip().lower()

while additional_task == "yes":
    new_task = input("Enter the new task: ").strip().split(",")
    to_do_list.extend(new_task)
    print("\nUpdated To-Do List:")
    for i, task in enumerate(to_do_list):
        print(f"{i + 1}. {task.strip()}")
    additional_task = input(
        "\nWould you like to add another task? (yes/no): ").strip().lower()
    if additional_task == "no":
        break
    else:
        print("\nInvalid input. Please enter 'yes' or 'no'.")
        additional_task = input(
            "\nWould you like to add another task? (yes/no): ").strip().lower()

if additional_task == "no":
    print("\nNo additional tasks added.")

else:
    print("\nInvalid input. Please enter 'yes' or 'no'.")
    additional_task = input(
        "\nWould you like to add another task? (yes/no): ").strip().lower()


data = dict(enumerate(to_do_list, start=1))
with open("to_do_list.json", "w", encoding="utf-8") as f:
    json.dump(data, f)
