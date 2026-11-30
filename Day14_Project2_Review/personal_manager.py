"""
Day 14 - Project 2: Personal Manager (reference solution)

A menu-driven command-line program with two tools:
  1. To-Do list manager  (add / view / complete / delete / filter by priority)
  2. Contact book        (add / search / update / delete, with phone/email checks)

Built only with things from Weeks 1-2: functions, lists, dicts, loops,
string methods and comprehensions. All data lives in memory (it is lost
when the program ends - on Day 16 you will learn to save it to a file).

Run:  python personal_manager.py

TRY TO BUILD YOUR OWN VERSION FIRST, then compare with this one.
"""

# ----------------------------------------------------------------------
# Data (kept in memory)
# ----------------------------------------------------------------------
# Each task is a dict:    {"id": 1, "title": "...", "priority": "high", "done": False}
# Each contact is a dict: {"name": "...", "phone": "...", "email": "..."}
tasks = []
contacts = []
next_task_id = 1   # increases every time we add a task, so ids never repeat

PRIORITIES = ("high", "medium", "low")


# ----------------------------------------------------------------------
# Input helpers
# ----------------------------------------------------------------------
def ask(prompt):
    """Read a line from the user and strip spaces.

    If input ends unexpectedly (for example when input is piped in and
    runs out), we return "0" so the menus exit cleanly instead of crashing.
    """
    try:
        return input(prompt).strip()
    except EOFError:
        print()
        return "0"


def ask_non_empty(prompt):
    """Keep asking until the user types something that is not empty."""
    while True:
        text = ask(prompt)
        if text and text != "0":
            return text
        if text == "0":
            return ""          # user wants to cancel
        print("  This cannot be empty. Type 0 to cancel.")


def ask_int(prompt):
    """Ask for a whole number. Return None if the input is not a number."""
    text = ask(prompt)
    if text.isdigit():
        return int(text)
    print("  Please type a number.")
    return None


def ask_priority():
    """Ask for a priority until it is high, medium or low (h/m/l also work)."""
    shortcuts = {"h": "high", "m": "medium", "l": "low"}
    while True:
        text = ask("Priority (high/medium/low) [medium]: ").lower()
        if text == "":
            return "medium"
        text = shortcuts.get(text, text)
        if text in PRIORITIES:
            return text
        if text == "0":
            return "medium"
        print("  Please type high, medium or low.")


# ----------------------------------------------------------------------
# To-Do list
# ----------------------------------------------------------------------
def add_task():
    """Ask for a title and priority, then add a new task."""
    global next_task_id
    title = ask_non_empty("Task title (0 to cancel): ")
    if not title:
        print("  Cancelled.")
        return
    priority = ask_priority()
    task = {"id": next_task_id, "title": title, "priority": priority, "done": False}
    tasks.append(task)
    next_task_id += 1
    print(f"  Added task #{task['id']}: {title} [{priority}]")


def format_task(task):
    """Return one task as a nice line of text."""
    mark = "[x]" if task["done"] else "[ ]"
    return f"  {task['id']:>3}. {mark} {task['title']:<30} ({task['priority']})"


def show_tasks(task_list, heading="Your tasks"):
    """Print a list of tasks, sorted by priority (high first)."""
    print(f"\n--- {heading} ---")
    if not task_list:
        print("  (no tasks)")
        return
    order = {"high": 0, "medium": 1, "low": 2}
    for task in sorted(task_list, key=lambda t: (t["done"], order[t["priority"]])):
        print(format_task(task))
    done_count = sum(1 for t in task_list if t["done"])
    print(f"  {done_count}/{len(task_list)} done")


def find_task(task_id):
    """Return the task with this id, or None if it does not exist."""
    for task in tasks:
        if task["id"] == task_id:
            return task
    return None


def complete_task():
    """Mark a task as done."""
    show_tasks(tasks)
    if not tasks:
        return
    task_id = ask_int("Task number to complete: ")
    if task_id is None:
        return
    task = find_task(task_id)
    if task is None:
        print(f"  No task with number {task_id}.")
    elif task["done"]:
        print("  That task is already done.")
    else:
        task["done"] = True
        print(f"  Well done! '{task['title']}' is complete.")


def delete_task():
    """Remove a task after asking for confirmation."""
    show_tasks(tasks)
    if not tasks:
        return
    task_id = ask_int("Task number to delete: ")
    if task_id is None:
        return
    task = find_task(task_id)
    if task is None:
        print(f"  No task with number {task_id}.")
        return
    answer = ask(f"Delete '{task['title']}'? (y/n): ").lower()
    if answer == "y":
        tasks.remove(task)
        print("  Deleted.")
    else:
        print("  Not deleted.")


def filter_tasks():
    """Show only tasks with one priority."""
    priority = ask_priority()
    matching = [t for t in tasks if t["priority"] == priority]
    show_tasks(matching, heading=f"{priority.capitalize()} priority tasks")


def todo_menu():
    """Loop for the To-Do sub-menu."""
    actions = {
        "1": add_task,
        "2": lambda: show_tasks(tasks),
        "3": complete_task,
        "4": delete_task,
        "5": filter_tasks,
    }
    while True:
        print("\n===== TO-DO LIST =====")
        print("1. Add task")
        print("2. View all tasks")
        print("3. Complete a task")
        print("4. Delete a task")
        print("5. Filter by priority")
        print("0. Back to main menu")
        choice = ask("Choose an option: ")
        if choice == "0":
            return
        action = actions.get(choice)
        if action is None:
            print("  Invalid choice, please try again.")
        else:
            action()


# ----------------------------------------------------------------------
# Contact book - validation
# ----------------------------------------------------------------------
def clean_phone(phone):
    """Remove spaces, dashes and brackets from a phone number."""
    for ch in " -()":
        phone = phone.replace(ch, "")
    return phone


def is_valid_phone(phone):
    """A valid phone has 7-15 digits and may start with '+'.

    Examples: '+91 98765 43210' -> True, '12ab' -> False
    """
    phone = clean_phone(phone)
    if phone.startswith("+"):
        phone = phone[1:]
    return phone.isdigit() and 7 <= len(phone) <= 15


def is_valid_email(email):
    """A simple email check using only string methods.

    Rules: exactly one '@', something before it, a '.' in the domain part,
    no spaces, and the domain does not start or end with '.'.
    """
    if " " in email or email.count("@") != 1:
        return False
    user, domain = email.split("@")
    if not user or "." not in domain:
        return False
    if domain.startswith(".") or domain.endswith("."):
        return False
    return True


def ask_phone(allow_blank=False):
    """Ask until a valid phone is typed (or blank, if allowed)."""
    while True:
        phone = ask("Phone: ")
        if allow_blank and phone == "":
            return ""
        if phone == "0":
            return None
        if is_valid_phone(phone):
            return clean_phone(phone)
        print("  Invalid phone. Use 7-15 digits, e.g. +91 98765 43210. (0 to cancel)")


def ask_email(allow_blank=False):
    """Ask until a valid email is typed (or blank, if allowed)."""
    while True:
        email = ask("Email: ").lower()
        if allow_blank and email == "":
            return ""
        if email == "0":
            return None
        if is_valid_email(email):
            return email
        print("  Invalid email, e.g. name@example.com. (0 to cancel)")


# ----------------------------------------------------------------------
# Contact book - actions
# ----------------------------------------------------------------------
def find_contact(name):
    """Return the contact with exactly this name (ignoring case), or None."""
    for contact in contacts:
        if contact["name"].lower() == name.lower():
            return contact
    return None


def show_contacts(contact_list, heading="Contacts"):
    """Print contacts in a small table, sorted by name."""
    print(f"\n--- {heading} ---")
    if not contact_list:
        print("  (no contacts)")
        return
    print(f"  {'Name':<20} {'Phone':<16} Email")
    print("  " + "-" * 55)
    for c in sorted(contact_list, key=lambda c: c["name"].lower()):
        print(f"  {c['name']:<20} {c['phone']:<16} {c['email']}")


def add_contact():
    """Ask for name, phone and email; refuse duplicates and bad data."""
    name = ask_non_empty("Name (0 to cancel): ").title()
    if not name:
        print("  Cancelled.")
        return
    if find_contact(name):
        print(f"  {name} already exists. Use 'Update' instead.")
        return
    phone = ask_phone()
    if phone is None:
        print("  Cancelled.")
        return
    email = ask_email()
    if email is None:
        print("  Cancelled.")
        return
    contacts.append({"name": name, "phone": phone, "email": email})
    print(f"  Saved {name}.")


def search_contacts():
    """Find contacts whose name, phone or email contains the search text."""
    text = ask("Search for: ").lower()
    if not text:
        print("  Nothing to search for.")
        return
    found = [
        c for c in contacts
        if text in c["name"].lower() or text in c["phone"] or text in c["email"]
    ]
    show_contacts(found, heading=f"Results for '{text}' ({len(found)})")


def update_contact():
    """Change the phone and/or email of a contact. Blank keeps the old value."""
    name = ask("Name of contact to update: ")
    contact = find_contact(name)
    if contact is None:
        print(f"  No contact called '{name}'.")
        return
    print(f"  Current phone: {contact['phone']}  |  email: {contact['email']}")
    print("  Press Enter to keep the current value.")
    phone = ask_phone(allow_blank=True)
    if phone is None:
        print("  Cancelled.")
        return
    email = ask_email(allow_blank=True)
    if email is None:
        print("  Cancelled.")
        return
    if phone:
        contact["phone"] = phone
    if email:
        contact["email"] = email
    print(f"  Updated {contact['name']}.")


def delete_contact():
    """Delete a contact after confirmation."""
    name = ask("Name of contact to delete: ")
    contact = find_contact(name)
    if contact is None:
        print(f"  No contact called '{name}'.")
        return
    if ask(f"Delete {contact['name']}? (y/n): ").lower() == "y":
        contacts.remove(contact)
        print("  Deleted.")
    else:
        print("  Not deleted.")


def contacts_menu():
    """Loop for the Contact book sub-menu."""
    actions = {
        "1": add_contact,
        "2": lambda: show_contacts(contacts),
        "3": search_contacts,
        "4": update_contact,
        "5": delete_contact,
    }
    while True:
        print("\n===== CONTACT BOOK =====")
        print("1. Add contact")
        print("2. View all contacts")
        print("3. Search")
        print("4. Update contact")
        print("5. Delete contact")
        print("0. Back to main menu")
        choice = ask("Choose an option: ")
        if choice == "0":
            return
        action = actions.get(choice)
        if action is None:
            print("  Invalid choice, please try again.")
        else:
            action()


# ----------------------------------------------------------------------
# Summary and main menu
# ----------------------------------------------------------------------
def show_summary():
    """Print a short dashboard of everything in the manager."""
    open_tasks = [t for t in tasks if not t["done"]]
    high = [t for t in open_tasks if t["priority"] == "high"]
    print("\n===== SUMMARY =====")
    print(f"  Tasks:    {len(tasks)} total, {len(open_tasks)} open, {len(high)} high priority open")
    print(f"  Contacts: {len(contacts)}")
    if high:
        print("  Do these first:")
        for t in high:
            print(f"    - {t['title']}")


def main():
    """Main menu loop. Runs until the user chooses 0."""
    print("Welcome to your Personal Manager!")
    while True:
        print("\n========== MAIN MENU ==========")
        print("1. To-Do list")
        print("2. Contact book")
        print("3. Summary")
        print("0. Exit")
        choice = ask("Choose an option: ")
        match choice:
            case "1":
                todo_menu()
            case "2":
                contacts_menu()
            case "3":
                show_summary()
            case "0":
                print("Goodbye! Have a productive day.")
                break
            case _:
                print("  Invalid choice, please type 0-3.")


if __name__ == "__main__":
    main()
