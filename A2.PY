m1=int(input("Enter the marks for subject 1:"))
m2=int(input("Enter the marks for subject 2:"))
m3=int(input("Enter the marks for subject 3:"))
t=m1+m2+m3
a=t/3
if a >90:
    print("grade A, Great")
elif a <90:
    print("grade B, Very Good")
elif a <80:
    print("grade C, Good")
elif a <70:
    print("grade D,Average")
elif a <20:
    print("grade F, Bad")       