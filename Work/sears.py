sears_height = 442 # meters
bill_thick = 0.11 * 0.001 # 0.11 mm = 0.11 * 0.001 meters
days = 1
while(bill_thick < sears_height):
    bill_thick *= 2
    days += 1

print(f"Days taken to exceed sears height = {days}")
