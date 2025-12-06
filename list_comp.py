user=int(input("enter a number: "))
odd_numbers= [num for num in range(1,user,2)]
print("here are all the odd number under ",user)
print(odd_numbers)
print("and more odd numbers:")
list_A=[11,13,15,17,19]
print(list_A)
list_fruits=['apple','banana','cherry']
print("Original Grocery list: ",list_fruits)
uppercase=[l.capitalize() for l in list_fruits]
print("the updated version: ",uppercase)