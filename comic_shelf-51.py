# === Stage 51: Шаблоны записей ===
# Project: ComicShelf
import copy


class ComicIssueTemplate:
    """Base template for creating comic issues."""

    def __init__(self, title, number, publisher, condition):
        self.title = title
        self.number = number
        self.publisher = publisher
        self.condition = condition

    def clone(self):
        return copy.copy(self)


class ComicIssueTemplateWithConditionOverride(ComicIssueTemplate):
    """Template that overrides the condition field with a default value."""

    DEFAULT_CONDITION = "mint"

    def __init__(self, title, number, publisher, condition=None):
        if condition is None:
            condition = self.DEFAULT_CONDITION
        super().__init__(title, number, publisher, condition)

    def clone(self):
        return ComicIssueTemplateWithConditionOverride(
            self.title, self.number, self.publisher, self.condition
        )


def create_issue(title, number, publisher, condition=None):
    """Factory helper to quickly create a comic issue."""
    return ComicIssueTemplateWithConditionOverride(
        title, number, publisher, condition
    )


def build_collection():
    """Demonstrate fast issue creation and field override."""
    issues = []
    issues.append(create_issue("The Adventures", 1, "Acme Comics"))
    issues.append(create_issue("The Adventures", 2, "Acme Comics"))
    issues.append(create_issue("Space Odyssey", 7, "Galaxy Press", "new"))
    return issues


if __name__ == "__main__":
    for issue in build_collection():
        print(
            f"{issue.title} #{issue.number} "
            f"({issue.publisher}, {issue.condition})"
        )
