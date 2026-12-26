temprature=int(input("enter todays temparature in celcius"))
if temprature<20:
   outfit="jacket"
   print("it is cold today")
   print("wear a",outfit)
else:
   outfit="t-shirt"
   print("it is warm today")
   print("wear a",outfit)
   
is_raining=input("is it raining today?(yes/no)") 
if is_raining=="yes":
   print("bring an umbrella")
wind_speed=int(input("enter the wind speed in kilometer per hour"))
if wind_speed>30:
   needs_windbreaker="yes"
   print("it is windy today")
   print("wear a wind breaker over your",outfit)
else:
   needs_windbreaker="no"
   print("it is calm today")
   print("no  wind breaker over your",outfit)
has_puddles=input("are there puddles in the ground?yes/no")
if has_puddles=="yes":
   shoes="boots"
   print("the ground the is wet")
   print("wear",shoes)
else:
   shoes="sneakers"
   print("the ground the is dry")
   print("wear",shoes)
print("")
print("weather check completed")
print("=====WEATHER OUTFIT PICKER=====")
print("temprature:",temprature)
print("outfit chosen:",outfit)
print("raining:", is_raining)
print("wind breaker needed",needs_windbreaker)
print("shoes chosen",shoes)
print("=====================================")