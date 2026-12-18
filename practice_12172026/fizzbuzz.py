def math(fizzbuzz):

    if fizzbuzz % 3 == 0 and fizzbuzz % 5 == 0:
        print("FizzBuzz")
    elif fizzbuzz % 3 == 0:
        print("Fizz")
    elif fizzbuzz % 5 == 0:
        print("Buzz")
    else:
        print("x")

def main():
    x = int(input("What's x?: "))
    math(x)

if __name__ == "__main__":
    main()
