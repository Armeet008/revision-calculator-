print("Revision Calculator")

subjects = int(input("How many subjects are you doing for alevels? "))
hours = float(input("How many hours do you want to revise each week? "))

hours_per_subject = hours / subjects

print("You should revise around", hours_per_subject, "hours per subject each week.")
