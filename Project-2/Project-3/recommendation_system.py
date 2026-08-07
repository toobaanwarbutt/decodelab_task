# DecodeLabs - Project 3
# AI Recommendation Logic

items = {
    "Python Programming": {"python", "coding", "programming"},
    "Machine Learning": {"machine learning", "ai", "python", "data science"},
    "Artificial Intelligence": {"ai", "artificial intelligence", "machine learning"},
    "Web Development": {"web", "html", "css", "javascript"},
    "Data Science": {"data science", "python", "data", "analytics"},
    "Cyber Security": {"cyber security", "security", "networking"},
    "Computer Vision": {"computer vision", "ai", "opencv", "image processing"}
}

print("===================================")
print("   AI Recommendation System")
print("===================================")

user_input = input(
    "\nEnter your interests separated by commas:\n> "
).lower()

user_preferences = {
    preference.strip()
    for preference in user_input.split(",")
    if preference.strip()
}

recommendations = []

for item, features in items.items():
    matching_preferences = user_preferences.intersection(features)
    score = len(matching_preferences)

    if score > 0:
        recommendations.append((item, score, matching_preferences))

recommendations.sort(key=lambda x: x[1], reverse=True)

print("\nRecommended Items:")
print("------------------")

if recommendations:
    for item, score, matches in recommendations:
        print(f"- {item} (Similarity Score: {score})")
        print(f"  Matched interests: {', '.join(matches)}")
else:
    print("No matching recommendations found.")
    print("Try interests such as AI, Python, coding, data science, web, or security.")

print("\nThank you for using the AI Recommendation System!")