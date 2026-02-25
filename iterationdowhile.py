#WAP to ask the user for an input to stop a loop or continue repeating after printing the iteration count using a do-while loop. 
i = 1
while True:
    print("Iteration count:", i)
    user_input = input("Enter 'stop' to end the loop, or any other key to continue: ")
    if user_input == "stop":
        break
    i += 1