v = 4
w = 5
x = 8
y = 2
z = 0
z = (v+w) * (x / y);   
print("Value of (v+w) * (x/ y) is ",  z)



name = "Sid"
age = 0
  
if name == "Sid" or name == "Sen" and age >= 2 : 
  print("Hello! Welcome.")
else :
  print("Good Bye!!")


#ACTIVITY 2
print("Enter a Number (Numerator): ")
numn = int(input())
print("Enter a Number (denominator): ")
numd = int(input())

if numn%numd==0:
  print("\n" +str(numn)+ " is divisible by " +str(numd))
else:
  print("\n" +str(numn)+ " is not divisible by " +str(numd))


#ACTIVITY 3
mean1 = 38
wrong_number=36
correct_number=56
total_number=40
#sum of 40 numbers
sum = mean1*total_number
print("the sum of 40 number: ",sum)

#correct sum of these numbers
num2=sum-((wrong_number)-(correct_number))
print("sum-((wrong_number)-(correct_number)): ",num2)

#the correct mean
mean2=num2/total_number
print(mean2)


#ACTIVITY 4
#Three cyclists are riding at the speed of 10,20,30 km/h. find the average and compare which cyclist is riding slower than the average speed?
a = int(input("enter a value: "))
b = int(input("enter value 2 :"))
c = int(input("enter value 3: "))
average = (a + b + c) / 3
print("The average speed is:", average)

if average > a and average > b and average > c:
    print("%d is higher than %d, %d, %d" %(average, a, b, c))
elif average > a and average > b:
    print("%d is higher than %d, %d" %(average, a, b))
elif average > a and average > c:
    print("%d is higher than %d, %d" %(average, a, c))
elif average > b and average > c:
    print("%d is higher than %d, %d" %(average, b, c))
elif average > a:
    print("%d is just higher than %d" %(average, a))
elif average > b:
    print("%d is just higher than %d" %(average, b))
elif average > c:
    print("%d is just higher than %d" %(average, c))
else:
    print("Invalid input! Please enter valid numbers for the speeds of the cyclists.")