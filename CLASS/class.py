#operators -> arithmetic, comparision, assignment
#arithmetic -> +, -, *, /
# 9 = 3*3 -> 9 is the square of 3. 3 is the square root of 9.
#print(3*3)
#to the power -> 2 ** 3
#14/5 = 2.8;  quotient -> 2, remainder -> 4 
# quotient -> 14//5
# remainder -> 14 % 5 (modulus)
#print(14%5); not equal to !=
#a = 4 #assignment
#print(3 == 3) #comparison
#print(3<=2)

s = 4
#s = s-1
s -= 1

s = s + 5

s+=5
#print(s)

#1. average -> 3 input numbers, and find their average
#2. user enter a amount, e.g. 5500; number of 100 rupee notes, 50 rupee notes, 20 rupee notes and 10 rupee notes.
#3. percentage of marks -> 

# (98 / 100) * 100



notes = int(input("enter the amount"))
# 450 -> 100 rupee notes = 4, 50 rupee notes = 1
# 450 / 100 -> 4, remain -> 50
# 450 / 100 -> quotient -> 4; remainder -> 50 -> // 50
n100 = notes//100
n50 = (notes%100)//50

#470-> 4 100 rs notes, 1 50 note, 1 20 notes/2 10 notes
n100=notes//100 #4
n50 = (notes%100)//50 #470/100-> 70 / 50 -> quotient 1, remainder -> 20
n20 = (notes%150)//20
n10 = (notes%150)//10 #2