# text="python"
# print(text[::-1])
#
#
# text=input("Enter string:")
#
# if text==text[::-1]:
#     print("palindrome")
# else:
#     print("not palindrome")
#
#
# num=int(input("Enter number:"))
#
# if num >1:
#     for i in range(2,int(num ** 0.5)+1):
#         if num % i==0:
#             print("NOt prime")
#             break
#         else:
#             print("prime")
# else:
#     print("not prime")


# num=int(input ("Enter number:"))
# fact=1
# for i in range(1,num+1):
#     fact *=i
# print("Factorial",fact)

# n=int(input("Enter terms:"))
# a,b=0,1
# for i in range (n):
#     print(a,end=" ")
#     a,b=b,a+b

# numbers=[1,2,3,2,4,3,5,7,3,5,1,9]
# duplicates=[]
# for num in numbers:
#     if numbers.count(num)>1 and num not in duplicates:
#         duplicates.append(num)
# print(duplicates)

# numbers=[10,20,40,30,40]
# unique=list(set(numbers))
# unique.sort()
# print("second largest:",unique[-2])

student={
    "name":"Akshata",
     "age":"21"
}
print(student["age"])

