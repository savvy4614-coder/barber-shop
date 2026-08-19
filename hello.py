age = input("what is your age? ")
# we convert the input  to a number (integer) so we can do math with it
age_num = int(age)
if age_num>= 18:
    print(f"you are {age_num}, you are expired")   
else: print( f"you are {age_num}, you are fresh" )