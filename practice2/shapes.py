def shapes(f):
    if f == "a * b":
        print("your shape is 2-dimensional")
    elif f == "a * b * c":
        print("your figure is 3-dimensional")
    elif f == "a * b * c * d":
        print("your polychora is 4-dimensional")
    else:
        print("error 101, shape not recognized")


def main():
    f = input("What's your formula: ")
    shapes(f)


if __name__ == "__main__":
    main()
