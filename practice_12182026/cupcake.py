def cupcakes():
    box = int(input("How many cupcakes are in one box?: "))
    sold = int(input("How many cupcakes were sold?: "))

    left = box - sold

    if left > 0:
        print("Cupcakes left over:", left)
    elif left == 0:
        print("All cupcakes were sold!")
    else:
        print("You sold more cupcakes than you had!")

def main():
    cupcakes()

if __name__ == "__main__":
    main()
