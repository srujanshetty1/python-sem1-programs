sub1=float(input("Enter the mark in subject1 :"))
sub2=float(input("Enter the mark in subject2 :"))
sub3=float(input("Enter the mark in subject3 :"))
sub4=float(input("Enter the mark in subject4 :"))

total=sub1+sub2+sub3+sub4 
avg=total/4

print(f"The total marks of the student is{total}")
print(f"The average marks of the is {avg}")

if avg>75:
    print(f"Congrats you got Grade A with average {avg}")
elif 75<avg>60:
    print(f" Good you got Grade B with average {avg}")
elif 60<avg>50:
    print(f"Nice you got Grade C with average {avg}")
elif 50<avg>40:
    print(f"Keep going you got Grade D with average {avg}")
else:
    print(f"Bad you got Grade Fail with average {avg}")