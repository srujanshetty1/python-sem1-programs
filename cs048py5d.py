sent=str(input("Enter the sentence :"))
start=input("Enter substrin to check at start :")
end=input("Enter substrin to check at end :")
word=input("Enter a word to search :")
str1=input("Enter the first string :")
str2=input("Enter the second string:")
old=input("Enter word to replace :")
new=input("Enter new word :")

a=sent.startswith(start)
b=sent.endswith(end)
c=word in sent
d=str1==str2
modi=sent.replace(old,new)

print("The sentence starts with",start," :",a)
print("The sentence ends with ",end," :",b)
print("The word ",word," exist in sentence :",c)
print("The string ",str1," and ",str2," are equal :",d)
print(f"Original sentence :{sent}")
print(f"Modified sentence :{modi}")