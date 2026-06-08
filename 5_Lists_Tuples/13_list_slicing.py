computer_parts = ['CPU', 'GPU', 'RAM', 'SSD', 'Motherboard']

print(computer_parts)
computer_parts[2] = "Mouse Ball"
print(computer_parts)
computer_parts[5:] = "turnkey"

computer_parts[len(computer_parts): ] =["turnkey"]

print(computer_parts)
