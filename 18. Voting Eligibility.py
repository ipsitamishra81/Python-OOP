age = 16
try:
    if age < 18:
        raise Exception("Not eligible to vote")
    else:
        print("Eligible to vote")
        
except Exception as e:
    print(e)