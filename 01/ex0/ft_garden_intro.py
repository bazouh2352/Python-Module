species = "Tulipe"
age_days = 30
height_cm = 101
unit = "cm"
if (height_cm >= 100) :
	unit = "m"
	height_cm = height_cm / 100
elif (height_cm < 1) :
	unit = "mm"
	height_cm = height_cm * 10

if __name__ == "__main__":
	print("=== Welcome to my garden ===")
	print(f"Plant: {species}")
	print(f"Height: {height_cm} {unit}")
	print(f"Age: {age_days} days")
	print("\n=== End of program ===")

class Plant:
	def __init__()