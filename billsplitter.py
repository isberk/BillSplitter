# write your code here
import random
party = int(input("Enter the number of friends joining (including you):\n"))
if party == 0 or party < 0:
    print("No one is joining for the party")
else:
    print("Enter the name of every friend (including you), each on a new line:\n")
    names = [input() for x in range(party)]
    bill = int(input("Enter the total bill value:\n"))
    lucky = True if input('Do you want to use the "Who is lucky?" feature? Write Yes/No:\n') == 'Yes' else False
    if lucky:
        lucky_one = random.choice(names)
        bill_each = round(bill / (party - 1), 2) if bill % party != 0 else bill // (party - 1)
        members = dict.fromkeys(names, bill_each)
        members[lucky_one] = 0
        print(f'{lucky_one} is the lucky one!')
        print(members)
    else:
        print("No one is going to be lucky")
        bill_each = round(bill/party, 2) if bill % party != 0  else bill // party
        members = dict.fromkeys(names,bill_each )
        print(members)