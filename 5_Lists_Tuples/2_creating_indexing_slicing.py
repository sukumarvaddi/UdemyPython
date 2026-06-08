computer_parts = ['CPU',
                  'GPU',
                  'RAM',
                  'SSD',
                  'Motherboard'
                  ]


for part in computer_parts:
    print(part)

print(computer_parts[2])

print(computer_parts[0:3])
print(computer_parts[-1])

partial_parts = computer_parts[1:4]
print(partial_parts[0][0])
# partial_parts[2][0] = "K"
partial_parts[0] = 'Graphics Card'
print(partial_parts)
print(computer_parts)
