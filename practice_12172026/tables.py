def multiplication(x):
    for i in range(1,11):
        print(f"{x} x {i} = {x * i}")

def main():
    x = int(input("What's x?: "))
    multiplication(x)

if __name__ == "__main__":
    main()

# type a number not a word
#type something like "52"
# do not type something like "hello world"
