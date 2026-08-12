
n=int(input("Enter number of Emp's : "))
list = []
print("-------------------------------------")
for i in range(n):
    salary=int(input("Enter salary's(In Thousand's) : "))
    list.append(salary)
print("-------------------------------------")
print(list)
print("-------------------------------------")
print("now sort the list")
print("-------------------------------------")
for i in range(n-1):
    for j in range(n-1-i):
        if list[j]>list[j+1]:
            list[j],list[j+1] = list[j+1],list[j]

print(list)            