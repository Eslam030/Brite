from contextvars import ContextVar

current_user: ContextVar[str | None] = ContextVar("current_user", default=None)


def set_current_user(user: str | None) -> None:
    current_user.set(user)

def get_current_user() -> str | None:
    return current_user.get()