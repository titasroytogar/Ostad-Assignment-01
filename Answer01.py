# Convert Celsius to Fahrenheit & Kelvin 
import math
# Take a input temperature in Celsius 
Celsius= float(input("Enter a temperature in Celsius:"))

# Convert to Fahrenheit & Kelvin
kelvin= Celsius + 273.15
Fahrenheit= (Celsius * 1.8) + 32

#Display the result (rounded 2 decimal )
print("Celsisus temperature is :" ,Celsius,"celsisus")
print("Kelvin temperature is :",round(kelvin, 2),"kelvin")
print("Fahrenheit temperature is :",round(Fahrenheit,2),"fahrenheit")
