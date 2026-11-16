 
# --- Assignment Operator (=) ---
# Store the points earned by 5 classroom teams
t1 = 120
t2 = 95
t3 = 140
t4 = 110
t5 = 85
 
# --- Arithmetic Operators (+, -, *, /) ---
# Calculate total and average points
total = t1 + t2 + t3 + t4 + t5
average = total / 5
 
print("Total points       :", total)
print("Average per team   :", average)
 
# Each point gives 2 reward stars
stars_per_point = 2
stars_reward = total * stars_per_point
print("Total reward stars :", stars_reward)
 
# --- Floor Division (//) and Modulus (%) ---
# Pack reward stars into boxes of 25 stars each
packs = stars_reward // 25
leftover = stars_reward % 25
 
print("Full boxes packed  :", packs)
print("Leftover stars     :", leftover)
 
# --- Comparison Operators (>, <, ==, >=) ---
# Compare this week's points with last week's points
last_week = 500
 
print("Better than last week? :", total > last_week)
print("Same as last week?     :", total == last_week)
print("At least as good?      :", total >= last_week)
 
# --- Assignment Operators (+=, -=) ---
# Bonus challenge adds 30 points to the total
total = total + 30
print("After bonus points :", total)
 
# 15 points are removed for missed tasks
total = total - 15
print("After missed tasks :", total)
 
# Final reward box count after all changes
reward_stars = total * stars_per_point
boxes = reward_stars // 25
 
print("Final boxes packed :", boxes)
