import time
total_amount = 20000
def atm_machine():
    entered_pin = 4532
    pin = int(input("Please enter your pin: ", ))
    if pin == entered_pin:
        global total_amount
        print(f"Total balance in account is {total_amount}")
        print("Money is withdrawing...")
        time.sleep(2)
        print(f"{amount_withdraw} amount has been withdraw.")
        total_amount = total_amount - amount_withdraw
        print(f"Total balance in account is {total_amount}")
    else:
        print("You have entered wrong pin.")
while True:
    print("-------------ATM MACHINE-------------")
    amount_withdraw = int(input("Enter amount to withdraw:", ))
    if amount_withdraw <= total_amount:
        atm_machine()
    else:
        print("insufficient balance")
        break