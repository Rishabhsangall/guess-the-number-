n=57
a=int(input("Quess the number: "))
while a!=n:
    print(a,"is not the right number, try again")
    a=int(input("Quess the number: "))
if a==n:
    print("You guessed the right number!")