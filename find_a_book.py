
# HCI Design Guidelines

guidelines = {
    "Requirement Analysis": [
        "Understand user needs",
        "Identify target users",
        "Study user requirements"
    ],

    "System Design": [
        "Keep interface simple",
        "Maintain consistency",
        "Use clear navigation"
    ],

    "Implementation": [
        "Use readable fonts",
        "Provide meaningful buttons",
        "Use proper colours"
    ],

    "Testing": [
        "Check usability",
        "Test user interaction",
        "Find and fix errors"
    ],

    "Maintenance": [
        "Update interface regularly",
        "Improve user feedback",
        "Fix reported problems"
    ]
}

print("HCI DESIGN GUIDELINES")

for activity, rules in guidelines.items():
    print("\n", activity)
    for rule in rules:
        print("-", rule)

# Search a guideline
search = input("\nEnter guideline to search: ").lower()

found = False

for activity, rules in guidelines.items():
    for rule in rules:
        if search in rule.lower():
            print("\nGuideline Found:", rule)
            print("Life Cycle Activity:", activity)
            found = True

if not found:
    print("Guideline not found!")
