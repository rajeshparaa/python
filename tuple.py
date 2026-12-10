coordinates=(28.4, 77.1) #small brackets define tuples
print(f"latitude:{coordinates[0]}")
print(f"longitude:{coordinates[1]}")
coordinates.append(88.9) #does not work because tuples are immutable
print(coordinates)

list(coordinates) #converts tuple to list
print(coordinates)

