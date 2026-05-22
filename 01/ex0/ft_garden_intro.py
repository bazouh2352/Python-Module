# species = "Tulipe"
# age_days = 30
# height_cm = 101
# unit = "cm"
# if (height_cm >= 100) :
# 	unit = "m"
# 	height_cm = height_cm / 100
# elif (height_cm < 1) :
# 	unit = "mm"
# 	height_cm = height_cm * 10

class Plant:
	def __init__(self, species, height_cm, age_days):
		self.age_days = age_days
		self.height_cm = height_cm
		self.species = species
	
	def show(self):
		print(f"{self.species} : {self.height_cm}cm, {self.age_days} old")


if __name__ == "__main__":
	plante = Plant("Tulipe", 90, 90)
	plante.show()

	print("=== Welcome to my garden ===")
	# print(f"Plant: {species}")
	# print(f"Height: {height_cm} {unit}")
	# print(f"Age: {age_days} days")
	print("\n=== End of program ===")
