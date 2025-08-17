print("Benladen Jaber { Sitech}")

print("mood tracker program")

print("hello ")


print("what are mood ?  (happy, sad, stressed )")






mood_counts = {}



for day in range(1, 8):
    mood = input(f"Day {day} - Enter your mood (happy, sad, stressed ): ").strip().lower()
    if mood in mood_counts:
        mood_counts[mood] += 1
    else:
        mood_counts[mood] = 1






total_entries = sum(mood_counts.values())






print("\nMood Tracker Results for the Week:")
for mood, count in mood_counts.items():
    percentage = (count / total_entries) * 100
    print(f"{mood.capitalize()} : {percentage: } % ")


print("benladen jaber with :  sitech ")
