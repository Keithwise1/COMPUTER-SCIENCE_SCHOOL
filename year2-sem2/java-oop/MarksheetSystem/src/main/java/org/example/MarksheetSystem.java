import java.util.Scanner;

public class MarksheetSystem {

    static Scanner input = new Scanner(System.in);
    static String[][] studentRecords = new String[5][11];


    public static void collectStudentInfo() {
        for (int student = 0; student < 5; student++) {

            System.out.print("Input Registration Number: ");
            studentRecords[student][0] = input.nextLine();
            System.out.print("Input Student's Full Name: ");
            studentRecords[student][1] = input.nextLine();


            for (int subject = 0; subject <= 4; subject++) {
                System.out.print("Enter mark for CCS220" + (subject + 1) + ": ");
                studentRecords[student][subject + 2] = input.nextLine(); // Store marks starting from column 2
            }
        }
    }


    public static void computeResults() {
        for (int student = 0; student < 5; student++) {
            double sumMarks = 0;
            double averageScore;
            String status, grade;


            for (int subject = 2; subject <= 6; subject++) {
                double marks = Double.parseDouble(studentRecords[student][subject]);
                sumMarks += marks;
            }


            averageScore = sumMarks / 5;


            if (averageScore >= 70) {
                status = "Passed";
                grade = "A";
            } else if (averageScore >= 60) {
                status = "Passed";
                grade = "B";
            } else if (averageScore >= 50) {
                status = "Passed";
                grade = "C";
            } else if (averageScore >= 40) {
                status = "Passed";
                grade = "D";
            } else {
                status = "Failed";
                grade = "F";
            }


            studentRecords[student][7] = String.format("%.2f", sumMarks);
            studentRecords[student][8] = String.format("%.2f", averageScore);
            studentRecords[student][9] = status;
            studentRecords[student][10] = grade;
        }
    }


    public static void generateReport() {
        System.out.println("\n\n");
        System.out.println("Student Performance Report");
        System.out.println("---------------------------------------------------------------------------------------------------------");
        System.out.println("Reg No.\tName\tCCS2201\t\tCCS2202\t\tCCS2203\t\tCCS2204\t\tCCS2205\tTotal\tAverage\tStatus\tGrade");
        System.out.println("----------------------------------------------------------------------------------------------------------");


        for (int student = 0; student < 5; student++) {

            System.out.print(studentRecords[student][0] + "\t\t");
            System.out.print(studentRecords[student][1] + "\t\t");


            for (int subject = 2; subject <= 6; subject++) {
                System.out.print(studentRecords[student][subject] + "\t\t");
            }

            // Print total, average, status, and grade
            System.out.print(studentRecords[student][7] + "\t\t");
            System.out.print(studentRecords[student][8] + "\t\t");
            System.out.print(studentRecords[student][9] + "\t\t");
            System.out.print(studentRecords[student][10] + "\t\n");
        }
    }

    public static void main(String[] args) {

        collectStudentInfo();


        computeResults();


        generateReport();
    }
}
