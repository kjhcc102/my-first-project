def greet(name):
    """사용자에게 인사합니다."""
    return f"안녕하세요, {name}님!"

def add(a, b):
    """두 숫자를 더합니다."""
    return a + b

if __name__ == "__main__":
    print(greet("세계"))
    print(add(1, 2))
