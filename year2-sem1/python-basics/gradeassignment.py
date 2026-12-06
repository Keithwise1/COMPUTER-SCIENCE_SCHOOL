import csv

# Function to calculate grade based on marks
def calculate_grade(marks):
    if marks >= 70:
        return 'A'
    elif marks >= 60:
        return 'B'
    elif marks >= 50:
        return 'C'
    elif marks >= 40:
        return 'D'
    else:
        return 'F'

# Function to print transcript
def print_transcript(transcript):
    print("\nTranscript:")
    for year, units in transcript.items():
        print(f"\nYear {year}:")
        for unit, details in units.items():
            print(f"Unit: {unit}, Marks: {details['Marks']}, Grade: {details['Grade']}")

# Function to award final grade
def award_final_grade(transcript):
    total_units = 0
    total_points = 0
    grade_points = {'A': 4, 'B': 3, 'C': 2, 'D': 1, 'F': 0}
    
    for year, units in transcript.items():
        for unit, details in units.items():
            total_units += 1
            total_points += grade_points[details['Grade']]
    
    gpa = total_points / total_units
    if gpa >= 3.5:
        return 'First Class Honors'
    elif gpa >= 3.0:
        return 'Second Class Honors (Upper Division)'
    elif gpa >= 2.0:
        return 'Second Class Honors (Lower Division)'
    elif gpa >= 1.0:
        return 'Pass'
    else:
        return 'Fail'

def main():
    # Read CSV file
    csv_file = input("Enter the path to the CSV file: ")
    transcript = {}
    
    try:
        with open(csv_file, newline='') as file:
            reader = csv.DictReader(file)
            for row in reader:
                year = int(row['Year'])
                unit = row['Unit']
                marks = int(row['Marks'])
                
                if year not in transcript:
                    transcript[year] = {}
                
                transcript[year][unit] = {
                    'Marks': marks,
                    'Grade': calculate_grade(marks)
                }
    except FileNotFoundError:
        print(f"File not found: {csv_file}")
        return
    except KeyError:
        print("CSV file format is incorrect. It should have columns: Year, Unit, Marks.")
        return

    print_transcript(transcript)
    final_grade = award_final_grade(transcript)
    print(f"\nFinal Award: {final_grade}")

if __name__ == "__main__":
    main()
