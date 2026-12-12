def volume(x,y,z):
    if volume == "multi":
        return x * y * z


def main():
    x = int(input("What's x ?: "))
    y = int(input("What's y ?: "))
    z = int(input("What's z ?: "))
    out = volume(x,y,z)
    print("The volume of your figure is", x * y * z)

    
    

if __name__ == "__main__":
    main()
