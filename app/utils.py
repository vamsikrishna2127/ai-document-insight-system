from typing import Any


def safe_execute(func, *args, **kwargs) -> Any:
    try:
        return func(*args, **kwargs)
    except Exception as e:
        return {"error": str(e)}