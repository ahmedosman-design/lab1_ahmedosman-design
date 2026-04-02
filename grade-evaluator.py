import csv

def read_grades(file_name):
    try:
        with open(file_name, 'r') as file:
            reader = csv.DictReader(file)
            return list(reader)
    except FileNotFoundError:
        print("Error: grades.csv not found")
        return []

def validate_grades(data):
    for row in data:
        score = float(row['Score'])
        if score < 0 or score > 100:
            print("Invalid score detected")
            return False
    return True

def validate_weights(data):
    total = 0
    formative = 0
    summative = 0

    for row in data:
        weight = float(row['Weight'])
        total += weight

        if row['Type'] == 'Formative':
            formative += weight
        else:
            summative += weight

    return total == 100 and formative == 60 and summative == 40

def calculate_totals(data):
    formative_score = 0
    summative_score = 0

    for row in data:
        score = float(row['Score'])
        weight = float(row['Weight'])

        if row['Type'] == 'Formative':
            formative_score += score * (weight / 100)
        else:
            summative_score += score * (weight / 100)

    return formative_score, summative_score

def resubmission(data):
    failed = []
    max_weight = 0

    for row in data:
        if row['Type'] == 'Formative':
            score = float(row['Score'])
            weight = float(row['Weight'])

            if score < 50:
                if weight > max_weight:
                    failed = [row['Assignment']]
                    max_weight = weight
                elif weight == max_weight:
                    failed.append(row['Assignment'])

    return failed

def main():
    data = read_grades('grades.csv')

    if not data:
        return

    if not validate_grades(data):
        return

    if not validate_weights(data):
        print("Invalid weight distribution")
        return

    formative, summative = calculate_totals(data)
    total = formative + summative

    gpa = (total / 100) * 5.0

    print("GPA:", round(gpa, 2))

    if formative >= 50 and summative >= 50:
        print("Status: PASSED")
    else:
        print("Status: FAILED")

        redo = resubmission(data)
        print("Resubmit:", redo)

main()
