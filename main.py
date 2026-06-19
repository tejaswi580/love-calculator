print("=" * 40)
print("❤️ LOVE CALCULATOR ❤️")
print("=" * 40)

# User Input
name1 = input("Enter First Name: ")
name2 = input("Enter Second Name: ")

# Combine Names
combined_name = name1.lower() + name2.lower()

# Calculate Score
score = 0

for char in combined_name:
    score += ord(char)

percentage = score % 101

# Match Message
if percentage >= 90:
    message = "Perfect Match ❤️"
elif percentage >= 70:
    message = "Great Match 😊"
elif percentage >= 50:
    message = "Good Friends 🤝"
else:
    message = "Needs More Time 😅"

# Output
print("\n" + "=" * 40)
print(f"{name1} ❤️ {name2}")
print(f"Love Percentage: {percentage}%")
print(f"Result: {message}")
print("=" * 40)