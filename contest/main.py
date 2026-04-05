from functools import wraps


def array_diff(a: list, b: list) -> list:
    """Решение для Задачи 1"""
    banned = set(b)
    return [x for x in a if x not in banned]


def sum_pairs(nums: list, target: int) -> list:
    """Решение для Задачи 2"""
    seen = set()

    for x in nums:
        need = target - x
        if need in seen:
            return [need, x]
        seen.add(x)

    return None


def remove_duplicate_ids(obj: dict) -> dict:
    """Решение для Задачи 3"""
    used = set()
    result = {}

    for key in sorted(obj.keys(), key=int, reverse=True):
        current = []
        local_seen = set()

        for ch in obj[key]:
            if ch in local_seen:
                continue
            local_seen.add(ch)

            if ch in used:
                continue

            current.append(ch)

        result[key] = current
        used.update(current)

    return {key: result[key] for key in sorted(result.keys(), key=int)}


def lazy(n):
    """Решение для Задачи 4"""

    def decorator(func):
        calls = 0

        @wraps(func)
        def wrapper(*args, **kwargs):
            nonlocal calls
            calls += 1

            if n > 0:
                if (calls - 1) % n == 0:
                    return func(*args, **kwargs)
                return None

            if n < 0:
                if calls % abs(n) == 0:
                    return None
                return func(*args, **kwargs)

            return func(*args, **kwargs)

        return wrapper

    return decorator