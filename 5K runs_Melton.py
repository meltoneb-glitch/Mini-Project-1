# 5Kruns_Melton.py
# Mini Project – 5K Running Tracker
# This program collects 5K run times in minutes,
# then calculates total runs, total minutes,
# average minutes per run, and average minutes per kilometer.

# Initialize variables
count = 0
total = 0

# Prompt user for input
minutes = input("Enter minutes for 5K run (Press Enter to stop): ")

# Loop until user presses Enter with no input
while minutes != "":
  
    # Convert input to integer
    minutes = int(minutes)

    # Add to total minutes
    total += minutes

    # Increase run count
    count += 1
  
    # Ask for next input
    minutes = input("Enter minutes for 5K run (Press Enter to stop): ")

# Perform calculations if at least one run was entered
if count > 0:
    average = total / count
    avg_km = average / 5

    print("\nResults:")
    print("Number of 5K runs:", count)
    print("Total minutes run:", total)
    print("Average minutes per 5K run:", round(average, 2))
    print("Average minutes per kilometer:", round(avg_km, 2))

else:
    print("No runs were entered.")
