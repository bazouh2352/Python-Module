def ft_water_reminder() :
	watering = input("How many days since last watering? : ")
	if int(watering) > 2:
		print("Go water those plants immediately !")
	else :
		print("Plants should be fine")