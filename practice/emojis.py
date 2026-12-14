def main():
    n = int(input("What's n?"))
    for i in range(n):
        print(goat(i))


def goat(n):
    return "🐐" * n


if __name__ == "__main__":
    main()

