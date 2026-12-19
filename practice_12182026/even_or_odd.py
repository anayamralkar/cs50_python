def evenodd(num):

    if num % 2 == 0:
        return "even"
    return "odd"

def main():
    num = int(input("enter number: "))
    print(evenodd(num))


if __name__ == "__main__":
    main()
