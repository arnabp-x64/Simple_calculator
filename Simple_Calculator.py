print("\n Welcome \n to Simple_Calculator➕➖❌➗")
input("press enter to continue\n")
print("INSTRUCTIONS:\n")
print("press +,-,*,/ for addition substraction multiplication and division");input()
print("Type pw to power.\n\n!!!❌ PLEASE DON'T INPUT LARGE VALUE. IT MAY CRASH❌!!!\n");input()
input("So Game on👊...\n")
while True:
    i = str(input("\ntype r to resume and e to exit : "))
    if i == "e":
        break
    elif i =="r":
        first_num = int(input("First number: "))
        Function = str(input("Function: "))
        second_num = int(input("Second number: "))
        if Function == "+": print(first_num+second_num)
        elif Function == "-": print(first_num-second_num)
        elif Function == "*": print(first_num*second_num)
        elif Function == "/": print(first_num/second_num)
        elif Function == "pw": print(first_num**second_num)
        else : print("Type a valid number or function")
    else:
        print("type something valid")    
        input()
print("THANK YOU FOR USING MY PROGRAM😀😀")
input("press enter to exit")
