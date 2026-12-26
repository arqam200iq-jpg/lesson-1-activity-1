print("=========SMART SCHOOL DAY PLANNER==========")
print("answer 3 quick questions and i will plan your day")
day=input("what day is it (monday to sunday)")
weather=input("what is the weather (sunny,rainy,cloudy)")
homework=input("is your homework done(yes/no)")
print()
print("your plan for",day,"is")
if day in ("saturday","sunday"):
    print("day type is weekend enjoy your free time")
elif day=="monday":
   print("day type first day of the week")
elif day=="tuesday":
   print("day type first day of the week")
elif day=="wednesday":
   print("day type first day of the week")
elif day=="thursday":
   print("day type first day of the week")
elif day=="friday":
   print("day type first day of the week")
else:
   print("not a proper day has been entered")
if weather=="sunny" and homework=="yes":
   print(" you may go to the park")
elif weather=="rainy" or weather=="cloudy":
    print("please take your umbrella")
elif not (homework=="yes"):
   print("please finish your home work")
else:
   print("go ahead and plan your day")

   