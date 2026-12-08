import random
ranges={
    "1":(1,10),
    "2":(1,50),
    "3":(1,100),
    "4":(1,727),
    "5":(1,1000)
}
print("choose your range future ohnepixel")
print(" type 1 for 1-10 range")
print(" type 2 for 1-50 range")
print(" type 3 for 1-100 range")
print(" type 4 for 1-727 range")
print(" type 5 for 1-1000 range")
choice=input("enter your choice:")
while choice not in ranges:
    choice=input("you stupid enter valid choice pls:")
max_num=ranges[choice][1]
secret_number=random.randint(1,max_num)
guess=0
print(f"alright fatass guess a number between 1 and {max_num} or you will be deported to a public execution in north korea")
while True:
    try:
        guess=int(input("enter your guess:"))
        if guess < 1 or guess > max_num:
            print(f"please enter a number between 1 and {max_num}")
            continue
        if guess == secret_number:
            print("mao zedong approves you win!!")
            break
        elif guess < secret_number:
            print("you fuckin too low")
        else:
            print("you fuckin suck too high")
    except ValueError:
        print(f"pls enter valid choice between 1 and {max_num} or you will get 7 vasectomies and you lost the game")
