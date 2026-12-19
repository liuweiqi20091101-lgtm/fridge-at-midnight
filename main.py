import os
line = "Opening the fridge at midnight is just checking if the leftovers have forgiven you yet — they haven't, and neither has the cheesecake."
try:
    os.makedirs('/output', exist_ok=True)
    open('/output/entry.txt', 'w').write(line)
except OSError:
    pass
print(line)
