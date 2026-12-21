# === Stage 49: Справка по командам ===
# Project: ComicShelf
HELP_COMMAND = "help"


def print_help():
    """Print a help message with the list of commands and examples."""
    print("ComicShelf help")
    print("Commands and examples:")
    print()
    print("add title <name> <publisher> <status>")
    print("Example: add title The Watchmen DC ongoing")
    print()
    print("add issue <title> <number> <publisher> <status>")
    print("Example: add issue The Watchmen 1 DC ongoing")
    print()
    print("list titles")
    print("Example: list titles")
    print()
    print("list issues <title>")
    print("Example: list issues The Watchmen")
    print()
    print("status <title>")
    print("Example: status The Watchmen")
    print()
    print("skip <title> <issue> <publisher>")
    print("Example: skip The Watchmen 4 DC")
    print()
    print("help")
    print("Example: help")


def show_command_examples():
    """Show a compact list of example command lines."""
    examples = [
        "add title The Watchmen DC ongoing",
        "add issue The Watchmen 1 DC ongoing",
        "list titles",
        "list issues The Watchmen",
        "status The Watchmen",
        "skip The Watchmen 4 DC",
        "help",
    ]
    for example in examples:
        print("Example: " + example)


def print_usage_for_command(command):
    """Print usage information for a single command."""
    usages = {
        "add title": "add title <name> <publisher> <status>",
        "add issue": "add issue <title> <number> <publisher> <status>",
        "list titles": "list titles",
        "list issues": "list issues <title>",
        "status": "status <title>",
        "skip": "skip <title> <issue> <publisher>",
        "help": "help",
    }
    usage = usages.get(command)
    if usage:
        print("Usage: " + usage)
    else:
        print("Unknown command: " + command)
