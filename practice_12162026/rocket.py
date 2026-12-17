#1. Rocket Countdown 🚀
#Write a function countdown(start) that counts down from start to 1, printing each number, and then
#prints "Liftoff! 🚀".
#• Example input: 5
#• Example output:
# 5
# 4
#3
#2
#1
#Liftoff! 🚀
#• Bonus: Add import time and time.sleep(1) so it waits 1 second between each number!
import time
def countdown(start):
    num = start   
    for i in range(num, 0, -1):
        time.sleep(1)
        print(i)
    

    print("Liftoff!")

def main():
    num = int(input("enter the number : "))
    countdown(num)

if __name__ == "__main__":
    main()
