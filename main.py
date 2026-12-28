"""Inert, researcher-owned Code Quality PR baseline."""


def duplicate_condition(value: int) -> str:
    if value > 0:
        return "positive"
    elif value > 0:
        return "duplicate"
    return "other"


def unreachable_statement() -> str:
    return "done"
    return "unreachable"


print("owned-turboquality-fixture")
