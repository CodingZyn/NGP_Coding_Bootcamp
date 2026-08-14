import numpy as np

reaction_times = [0.52, 0.61, 0.48, 0.73, 0.57]

print("Reaction times:", reaction_times)
print("Number of reaction times:", len(reaction_times))

print("First reaction time:", reaction_times[0])
print("Second reaction time:", reaction_times[1])
print("Third reaction time:", reaction_times[2])

print("Last reaction time:", reaction_times[-1])

print("First three reaction times:", reaction_times[0:3])
print("Reaction times from index 2 to the end:", reaction_times[2:])
print("Last three reaction times:", reaction_times[-3:])

print("The fourth reaction time is:", reaction_times[3])
print("The second to last reaction time is:", reaction_times[-2])
print("The first two reaction times are:", reaction_times[0:2])


print(" ")
print("Moving onto numpy arrays...")

reaction_time_array = np.array(reaction_times)

print("Reaction time array:", reaction_time_array)
print("Array shape:", reaction_time_array.shape)

reaction_times_ms = reaction_time_array * 1000
print("Reaction times (ms):", reaction_times_ms)


print(" ")
print("Moving on to IF statements...")

reaction_time = 0.55

if reaction_time <= 0.55:
    print("fast")
elif reaction_time <= 0.70:
    print("medium")
else:
    print("slow")


    
print(" ")
print("Moving on to FOR loops...")

for rt in reaction_times:
    if rt <= 0.55:
        print(rt, "fast")
    elif rt <= 0.65:
        print(rt, "medium")
    else:
        print(rt, "slow")


fast_count = 0

for reaction_time in reaction_times:
    if reaction_time <= 0.55:
        fast_count = fast_count + 1

print("Number of fast trials:", fast_count)

slow_count = 0

for reaction_time in reaction_times:
    if reaction_time > 0.60:
        slow_count = slow_count + 1

print("Number of slow trials:", slow_count)

total_reaction_time = 0

for rt in reaction_times:
     total_reaction_time = total_reaction_time + rt

print("Total reaction time:", round(total_reaction_time, 3))

mean_reaction_time = total_reaction_time / len(reaction_times)
print("Mean reaction time:", round(mean_reaction_time, 3))

print("NumPy mean reaction time:", (np.mean(reaction_time_array)))


countdown = 3

while countdown > 0:
    print(countdown)
    countdown = countdown - 1

print("Go!")


index = 0

while index < len(reaction_times):
    print("Index:", index, "Reaction time:", reaction_times[index])
    index = index + 1



index = 0

while index < len(reaction_times):
    reaction_time = reaction_times[index]
    if reaction_time <= 0.55:
        print("Index:", index, "Reaction time:", reaction_time, "fast")
    elif reaction_time <= 0.70:
        print("Index:", index, "Reaction time:", reaction_time, "medium")
    else:
        print("Index:", index, "Reaction time:", reaction_time, "slow")
    index = index + 1

