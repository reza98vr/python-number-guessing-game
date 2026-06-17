import random 

secret_guess = random.randint(1,20)

guess_user=0


print("..............")


while True :
    try:
        gess= int(input("whats your guess ? "))
        guess_user+=1
        
        if gess < secret_guess:
            print("The number is bigger")
            
            
        elif  gess > secret_guess:
            print("the num is Smaller ")
            
        
        else:
            print(f"You guessed the number : {secret_guess}correctly.")
            print(f"You succeeded {guess_user} times, boy ")
            break
            
    except ValueError :
        print(" Please enter number")     
        
        
        
           