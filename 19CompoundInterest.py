# Compound Interest calculator

principle = 0
rate = 0
time = 0
while True: #principle <= 0: instead of this write 
    principle = float(input("Enter principle amt: "))
    if principle < 0:
        print("can't be less than 0")
    else:
        break
while True: #rate <= 0: instead of this write 
    rate = float(input("Enter Interest rate amt: "))
    if rate < 0:
        print("can't be less than 0")  
    else:
        break  
while True: #time <= 0: instead of this write 
    time = int(input("Enter time: "))
    if time < 0:
        print("can't be less than 0") 
    else:
        break 
total = principle * pow((1 + rate / 100),time)
print(f"Balance after {time}yrs : {total: .2f}")                  