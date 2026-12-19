def star_triangle(rows, symbol):
    for i in range(1, rows + 1):
        print(symbol * i)

def main():
    rows = int(input("How many rows? "))
    symbol = input("What emoji do you want to use? ")
    star_triangle(rows, symbol)

if __name__ == "__main__":
    main()
