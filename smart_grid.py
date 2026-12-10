temp=float(input("Enter current grid temperature:"))
if temp >= 60:
    print("Critical:Turn off power!")
elif temp >=40:
    print("Warnings:Turn on cooling fan.")
else:
    print("Everything is normal")
