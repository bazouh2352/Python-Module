class Plant:
	def __init__(self, species, height_cm, age_days):
		self.age_days = age_days
		self.height_cm = height_cm
		self.species = species
	
	def show(self):
		print(f"{self.species} : {self.height_cm}cm, {self.age_days} old")