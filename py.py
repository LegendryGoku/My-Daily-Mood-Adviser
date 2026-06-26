# My Daily Mood Advisor

from datetime import datetime

# Get user input
name = input("Enter your name: ")
mood = input("How are you feeling today? (happy/sad/tired/excited): ").lower()
energy = int(input("Enter your energy level (1-10): "))

print("\n--- Daily Mood Report ---")
print("Hello,", name + "!")

# Mood advice using conditional statements
if mood == "happy":
    print("😊 Great! Keep spreading your positive energy.")
elif mood == "sad":
    print("💙 Take some time to relax and talk to someone you trust.")
elif mood == "tired":
    print("😴 Make sure you get enough rest and drink plenty of water.")
elif mood == "excited":
    print("🎉 Awesome! Use your excitement to achieve something great today.")
else:
    print("🌟 Every day is a new opportunity. Stay positive!")

# Energy level advice
if energy >= 8:
    print("⚡ Your energy is high! It's a great day to be productive.")
elif energy >= 5:
    print("🙂 You have a moderate energy level. Pace yourself and stay focused.")
else:
    print("🌙 Your energy is low. Take breaks and get some rest.")

# Display current date and time
now = datetime.now()

print("\nCurrent Date:", now.strftime("%d-%m-%Y"))
print("Current Time:", now.strftime("%I:%M:%S %p"))

print("\nHave a wonderful day,", name + "!")