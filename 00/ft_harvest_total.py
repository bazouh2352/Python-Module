def ft_harvest_total():
	harvest = 0
	for i in range(1, 4):
		harvest = harvest + int(input(f"harvest day {i}: "))
	print(f"total harvest: {harvest}")