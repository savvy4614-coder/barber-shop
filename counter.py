#  type: a number that can be used to keep track of how many times something has happened
user_input = input("Enter a starting number: ")
count = int(user_input)
while count <= 10:
    print(f"count is at: {count}")
    count += 1 
    # shorthand for count = count + 1
    # range(start, end) stops right before the 'stop' number
for count in range(1, 10):
    print(f"count is at: {count}")