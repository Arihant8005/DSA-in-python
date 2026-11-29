# Each lemonade costs $5, and you start with $0 change. Customers pay in order with $5, $10, or $20 bills (bills).
# Return true if you can give exact change to every customer, or false if you run out of change.
# T.C = O(n)
# S.C = O(1)


def lemonadeChange(bills):
    five = ten = 0

    for bill in bills:
        if bill == 5:
            five += 1
        elif bill == 10:
            if five == 0:
                return False
            five -= 1
            ten += 1
        else:
            if ten >= 1 and five >= 1:
                five -= 1
                ten -= 1
            elif five >= 3:
                five -= 3
            else:
                return False

    return True