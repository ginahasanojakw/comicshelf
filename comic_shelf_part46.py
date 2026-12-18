# === Stage 46: Подкоманды изменения ===
# Project: ComicShelf
def build_subparsers(sub):
    sub.add_parser("edit", help="edit an issue")
    sub.add_parser("delete", help="delete an issue")
    sub.add_parser("report", help="report gaps in the collection")


def parse_edit_args(args):
    return args.series, args.title, args.issue, args.publisher, args.status


def parse_delete_args(args):
    return args.series, args.issue


def parse_report_args(args):
    return args.series, args.status, args.from_issue, args.to_issue


def format_edit_output(series, title, issue, publisher, status):
    return f"{series}: {title} #{issue} ({publisher}) -> {status}"


def format_delete_output(series, issue):
    return f"{series}: deleted #{issue}"


def format_report_output(series, status, from_issue, to_issue):
    return f"{series}: {status} from #{from_issue} to #{to_issue}"


def get_parser():
    parser = argparse.ArgumentParser(prog="ComicShelf", description="Comic collection manager")
    sub = parser.add_subparsers(dest="command")
    build_subparsers(sub)
    edit = sub.add_parser("edit", help="edit an issue")
    edit.add_argument("series", help="series name")
    edit.add_argument("title", help="issue title")
    edit.add_argument("issue", type=int, help="issue number")
    edit.add_argument("publisher", help="publisher name")
    edit.add_argument("status", help="issue status")
    delete = sub.add_parser("delete", help="delete an issue")
    delete.add_argument("series", help="series name")
    delete.add_argument("issue", type=int, help="issue number")
    report = sub.add_parser("report", help="report gaps in the collection")
    report.add_argument("series", help="series name")
    report.add_argument("status", help="status to report on")
    report.add_argument("from_issue", type=int, help="start issue number")
    report.add_argument("to_issue", type=int, help="end issue number")
    return parser
