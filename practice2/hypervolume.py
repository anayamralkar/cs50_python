def hypervolume(a,b,c,d):
    return a * b * c * d


def main():
    a = int(input("What's a: "))
    b = int(input("What's b: "))
    c = int(input("What's c: "))
    d = int(input("What's d: "))
    out = hypervolume(a,b,c,d)
    print("The hypervolume of your polychora is", out )


if __name__ == "__main__":
    main()
