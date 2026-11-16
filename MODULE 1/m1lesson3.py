# PART 1: Ask the agent for their details
name = input("Enter your real name, Agent: ")
gadget = input("Enter your favorite gadget: ")

# PART 2: Store the agent's details using different data types
an = 4
sr = 12
mn = 9
height = 1.62
is_active = True

# PART 3: Print each detail along with its data type
print("Name:", name, "-> type:", type(name))
print("Gadget:", gadget, "-> type:", type(gadget))
print("Agent Number:", an, "-> type:", type(an))
print("Speed Rating:", sr, "-> type:", type(sr))
print("Mission Count:", mn, "-> type:", type(mn))
print("Height (m):", height, "-> type:", type(height))
print("Is Active:", is_active, "-> type:", type(is_active))

# PART 4: Typecast the numbers and true/false value into text
ant = str(an)
mnt = str(mn)
srt = str(sr )
status_text = str(is_active)

print("Agent Number as text:", ant, "-> type:", type(ant))
print("Mission Count as text:", mnt, "-> type:", type(mnt))
print("Speed Rating as text:", srt, "-> type:", type(srt))
print("Status as text:", status_text, "-> type:", type(status_text))

# PART 5: Slice the name to create a secret code name
f3 = name[0:3]
ll = name[-1:]
code_name = f3 + ll
print("First 3 letters of the name:", f3)
print("Last letter of the name:", ll)
print("Code Name:", code_name)

# PART 6: Reverse the gadget name using slicing
reversed_gadget = gadget[::-1]
print("Reversed Gadget Name:", reversed_gadget)

# PART 7: Join everything together to build the final badge message
badge_line_1 = "AGENT " + code_name.upper()
badge_line_2 = "ID: " + ant + " | MISSIONS: " + mnt
badge_line_3 = "SPEED: " + srt + " | ACTIVE: " + status_text
badge_line_4 = "SECRET GADGET CODE: " + reversed_gadget.upper()

# PART 8: Print the complete secret agent badge
print("")
print("===== SECRET AGENT BADGE =====")
print(badge_line_1)
print(badge_line_2)
print(badge_line_3)
print(badge_line_4)
print("===============================")
