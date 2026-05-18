def ft_count_harvest_recursive():
	remaining = int(input("Days until harvest: "))
	ft_count_harvest_recursive_helper(remaining)
	print("Harvest time !")

def ft_count_harvest_recursive_helper(remaining):
	if remaining > 0:
		ft_count_harvest_recursive_helper(remaining - 1)
		print(f"Day {remaining}")
	