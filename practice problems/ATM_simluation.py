'''
problem statement:

simulate the ATM system:
1.Correct pin is required
2.withdrawl only if sufficient balance is available
initial balance = 5000
                       pin check
                          |
                        Balance check
                          |
                       withdrawl the amount
                           
                        Balance = 5000
                        pin = input()
                           amount = input()
                           if balance > amount :
                               balance = balance - amount
                               display the updated balance
                            else:
                               insufficient funds
                else:
                    print(Invalid pin)

'''
balance = 5000

#Taking the pin input
pin = int(input("Enter the pin :"))

#checking the pin

if pin == 1234:
    #withdrawl amount input
    amount = int(input("Enter the withdrawl amount: "))
    if amount <= balance:
       #Deduct the amount from balance
       balance = balance - amount

       #Display the updated amount
       print("withdrawl is successful")
       print("Remaining balance :", balance)
    else:
        print("Less amount")
          
else:
    print("Invalid pin")
   