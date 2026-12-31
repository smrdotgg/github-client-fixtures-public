def greet(name):
    label = name.strip()
    message = f"Hi, {label}!"
    return message


if __name__ == "__main__":
    print(greet("fixture"))
