# instagram : @Umang.66
#  instagram 2 : @thelatenightcoder



import random
print(" -----SLOT MACHINE GAME----- ")
player_balance = int(input("Enter Your Balance (Minimum Balance is 5000 INR) > "))


symbols = ["🍒 ", "🍌 ","🍓 ","🍋 "]
results = []


    
def random_symbol_generator():
    results.clear()
    for i in range(3):
        results.append(random.choice(symbols))
    print(results)
    return results
    
    
def withdraw_money():
    
    global player_balance
    withdraw = int(input("Enter amount You Want to Withdraw > "))
    player_balance = player_balance - withdraw
    print(f"Your {withdraw}inr withdraw Sucessfully")
    print(f"Your Balance is {player_balance}")
# def withdraw_money():
#     global player_balance
#     withdraw = int(input("Enter amount You Want to Withdraw > "))
#     player_balance -= withdraw
#     print(f"Your {withdraw} INR withdrawn successfully")

    

def deposit_money(deposit):
    global player_balance
    deposit = int(input("Enter amount You Want to deposit > "))
    player_balance  = player_balance + deposit
    print(f"Your {deposit}inr Credited To Your BET Account Sucessfully")
    




if player_balance >= 5000:
    print("Now You Can Play Game: ENJOY :)")
    while(1):
        
        user_operations = int(input("Select Operation\n1> PLAY\n2> DEPOSIT MONEY\n3> WITHDRAW MONEY\n4> VIEW BALANCE\n "))
        if(user_operations == 1):
            
            random_symbol_generator()
            player_balance = player_balance - 100
            
            
            if(results[0] == results[1] == results[2] ):
                if(results[0] == "🍋 " ):
                    print("-----JACKPOT ! Congratulations-----")
                    player_balance = player_balance * 5
                    print(f"Your Balance is 5x {player_balance}")
                if(results[0] == "🍓 " ):
                    print("-----JACKPOT ! Congratulations-----")
                    player_balance = player_balance * 2
                    print(f"Your Balance is 2x {player_balance}")
                if(results[0] == "🍌 " ):
                    print("-----JACKPOT ! Congratulations-----")
                    player_balance = player_balance * 3
                    print(f"Your Balance is 3x {player_balance}")
                if(results[0] == "🍒 " ):
                    print("-----JACKPOT ! Congratulations-----")
                    player_balance = player_balance * 10
                    print(f"Your Balance is 10x {player_balance}")
            
                    
                
                    
                
                
        elif(user_operations == 2):
            deposit_money()
        elif(user_operations == 3):
            withdraw_money()
        elif(user_operations == 4):
            print(f"Your Balance is {player_balance}")
        
        
        
else:
    print("Not Enough Money to Play Sorry , Good bye")



    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
