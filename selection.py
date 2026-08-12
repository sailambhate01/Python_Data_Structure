n=int(input("Enter a number of employe: "))
salary=[]
for i in range(n):
    list=int(input("Enter the salary: "))
    salary.append(list)

print("-------------------------------")
print(salary)
print("-------------------------------")


for i in range(n):
    for j in range( n-i-1):
        if salary[j]>salary[j + 1]:
            salary[j], salary[j + 1] = salary[j + 1], salary[j]


print(salary)
