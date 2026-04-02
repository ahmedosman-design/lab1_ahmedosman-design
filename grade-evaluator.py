import csv
import sys
import os

def load_csv_data():
    """
    Prompts the user for a filename, checks if it exists,
    and extracts all fields into a list of dictionaries.
    """
    filename = input("Enter the name of the CSV file to process (e.g., grades.csv): ")

    if not os.path.exists(filename):
        print(f"Error: The file '{filename}' was not found.")
        sys.exit(1)

    assignments = []

    try:
        with open(filename, mode='r', encoding='utf-8') as file:
            reader = csv.DictReader(file)
            for row in reader:
                assignments.append({
                    'assignment': row['Assignment'],
                    'group': row['Type'],
                    'score': float(row['Score']),
                    'weight': float(row['Weight'])
                })
        return assignments

    except Exception as e:
        print(f"An error occurred while reading the file: {e}")
        sys.exit(1)


def evaluate_grades(data):
    print("\n--- Processing Grades ---")

    total_weight = 0
    formative_weight = 0
    summative_weight = 0

    formative_score = 0
    summative_score = 0

    failed_formative = []
    max_weight = 0

    for item in data:
        score = item['score']
        weight = item['weight']
        group = item['group']

        # ✅ Grade validation
        if score < 0 or score > 100:
            print("Invalid score detected")
            return

        total_weight += weight

        if group == "Formative":
            formative_weight += weight
            formative_score += score * (weight / 100)

            if score < 50:
                if weight > max_weight:
                    failed_formative = [item['assignment']]
                    max_weight = weight
                elif weight == max_weight:
                    failed_formative.append(item['assignment'])

        else:
            summative_weight += weight
            summative_score += score * (weight / 100)

    # ✅ Weight validation
    if total_weight != 100 or formative_weight != 60 or summative_weight != 40:
        print("Invalid weight distribution")
        return

    total = formative_score + summative_score
    gpa = (total / 100) * 5.0

    print(f"GPA: {round(gpa, 2)}")

    # ✅ Pass/Fail
    if formative_score >= 50 and summative_score >= 50:
        print("Status: PASSED")
    else:
        print("Status: FAILED")
        print("Resubmit:", failed_formative)


if __name__ == "__main__":
    course_data = load_csv_data()
    evaluate_grades(course_data)
