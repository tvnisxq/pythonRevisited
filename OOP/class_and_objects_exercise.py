#!/bin/env python3

class Car:
	# Method
	def display_info(self):
		print("Brand:", self.brand)
		print("Color:", self.color)

# Creating objects
s1 = Car()
s2 = Car()

# Assigning values
s1.brand = "Toyota"
s1.color = "Red"

s2.brand = "BMW"
s2.color = "Black"


s1.display_info()
print("\n")
s2.display_info()
