def ft_seed_inventory(seed_type: str, quantity: int, unit: str) -> None:
	res = f"{seed_type.capitalize()} seeds: "
	if unit == "area" :
		res = res + f"covers {quantity} square meters"
	elif unit == "packets" :
		res = res + f"{quantity} {unit} available"
	elif unit == "grams" :
		res = res + f"{quantity} {unit} total"
	else :
		res = res + "Unknown unit type"
	print(res)