
#  functions = sum(), max(), min()

scores = [241,424,434,2444,4,42476786,242,424,424,24,424,242,324,24,4,24]
total = sum(scores)
print(f"the total number = {total}")

sum = 0 
for score in scores:
    sum+=score
    print (f" the sum is {sum}")
print(f"the total sum is {sum}")

highest = max(scores)
print(f"heighest score is {highest}")
#               OR
heighest = 0 
for score in scores:
    if score > heighest:
        heighest = score
print(heighest)
        
        
lowest = min(scores)
print(f"the lowest score is {lowest}")
