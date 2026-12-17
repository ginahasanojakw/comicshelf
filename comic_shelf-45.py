# === Stage 45: Интерактивное меню ===
# Project: ComicShelf
"""ComicShelf step 45: interactive command menu for the 'issue' entity.

Commands are stored in a dictionary. Each command receives a single argument
on the command line and prints the corresponding help text. The dictionary is
self-describing, so adding a new command only requires one entry.
"""

ISSUE_COMMANDS = {
    "help": (
        "Available commands for an issue:\n"
        "  new       - create a new issue\n"
        "  show      - show details of an issue\n"
        "  update    - update fields of an issue\n"
        "  add_series - add this issue to a series\n"
        "  help      - show this help\n"
        "  quit      - leave the issue menu"
    ),
    "new": (
        "Create a new issue. Enter the title, issue number, publisher and\n"
        "condition separated by commas, e.g.:\n"
        "  'Sandman, 1, DC Comics, new'\n"
        "Use 'none' for any optional field you do not want to set."
    ),
    "show": (
        "Show the details of an issue. Enter the issue number, e.g. '1'."
    ),
    "update": (
        "Update the fields of an issue. Enter the issue number, e.g. '1'."
    ),
    "add_series": (
        "Add this issue to a series. Enter the series name, e.g. 'Sandman'."
    ),
    "quit": (
        "Leave the issue menu and return to the main menu."
    ),
}


def issue_menu(issue_store):
    """Run the interactive issue command menu.

    ``issue_store`` is any object exposing an ``issues`` collection whose
    elements are issue records. The menu loops until the user chooses to quit.
    """
    print("Issue menu")
    while True:
        raw = input("issue> ").strip()
        if not raw:
            continue
        parts = raw.split(None, 1)
        command = parts[0].lower()
        argument = parts[1].strip() if len(parts) > 1 else ""

        if command not in ISSUE_COMMANDS:
            print("Unknown command. Type 'help' for a list of commands.")
            continue

        print(ISSUE_COMMANDS[command])

        if command == "quit":
            print("Returning to the main menu.")
            return
        if command == "help":
            continue

        if command == "new" and argument:
            _create_issue(issue_store, argument)
        elif command == "show" and argument:
            _show_issue(issue_store, argument)
        elif command == "update" and argument:
            _update_issue(issue_store, argument)
        elif command == "add_series" and argument:
            _add_to_series(issue_store, argument)
        else:
            print("This command needs an argument. Type 'help' for details.")


def _create_issue(issue_store, argument):
    """Create a new issue from a comma-separated argument string."""
    fields = [f.strip() for f in argument.split(",")]
    title = fields[0]
    number = fields[1] if len(fields) > 1 else ""
    publisher = fields[2] if len(fields) > 2 else ""
    condition = fields[3] if len(fields) > 3 else ""
    issue_store.add_issue(title, number, publisher, condition)
    print(f"Added issue: {title} #{number}")


def _show_issue(issue_store, argument):
    """Display the details of an issue identified by its number."""
    issue_store.show_issue(argument)


def _update_issue(issue_store, argument):
    """Update the fields of an issue identified by its number."""
    issue_store.update_issue(argument)


def _add_to_series(issue_store, argument):
    """Associate an issue with a series identified by its name."""
    issue_store.add_to_series(argument)
