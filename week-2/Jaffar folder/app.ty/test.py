# mylist=['1','2','3','4','5','6']
# a='5'
# for i in mylist:
#     print(max))

user_input=input('Enter the text:')
vowels=['a','e','i','o','u']
count=0
mydict={'a':1,'e':1,'i':1,'o':1,'u':1}
for i in user_input:
    if i in vowels:
        count+=1

print(count)  
print(mydict)


# students={"Alice":{"math":90,"science":85},"Bob":{"math":70,"science":80},
#           "charlie":{"math":88,"science":98}}

# if students{"Alice"}{"math"}>85 or{"Alice"}{"science"}>85:
#         print("1st")
# elif students["Bob"]["math"]>85 or ["Bob"]["science"]>85:
#         print("1st")
# elif students["charlie"]["math"]>85 or ["charlie"]["science"]>85:
#         print("1st")
# else:
#     print("no one is first")