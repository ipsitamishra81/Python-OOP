class InsufficientBalanceError(Exception):
    pass

balance = 1000

try:
    withdraw = 2000
    if withdraw > balance:
        raise InsufficientBalanceError("Not enough balance")

except InsufficientBalanceError as e:
    print(e)