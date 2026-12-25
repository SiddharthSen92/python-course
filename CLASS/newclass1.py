#Title
#if, else
#NUM > 0 -> CONDITION
#if condition:

# a = SHAURYA: S->0, H->1, A->2,...., A->6 ; -7
# S -> -7, H->-6, A

#a=HELLO; H -> 0; H -> -5
#SIDDHARTHA -> 9 ; -5

# a[0]; a[1]; a[0:3]

num = 3 #DATATYPE? INTEGER
if num > 0: #indentation-> python spaces
    print(num, "is a positive number.") #statement
else:
    print(num,"is not a positive number.")


num = -1
if num > 0:
    print(num, "is a positive number.")

#PALINDROME
shr = input("enter a text: ") #string datatype
rev_shr = shr[::-1] #reverse the string
if shr == rev_shr:
    print(shr, "is a palindrome")
else:
    print(shr, "is not a palindrome")

#PROFIT-LOSS

#GREATER-SMALLER

#ODD-EVEN