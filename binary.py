n = int(input("Enter number of customer accounts : "))
list = []
for i in range(n):
    id = int(input("Enter customer id's  :"))
    list.append(id)
    
    print(list)

key = int(input("Enter id to search :"))

a = 0
b = len(list) - 1
while a <= b :
    c = (a + b) // 2
    if list[c]==key:
        print("Customer account found at index :",c)
        break
    elif list[c] < key :
        a = c + 1
    else :
        b = c - 1
else :
    print("Account not found")