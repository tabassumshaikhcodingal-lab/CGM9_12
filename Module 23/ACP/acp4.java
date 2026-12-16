
import java.util.Scanner;

public class acp4 {
    public static void main(String[] args) {

        Scanner sc = new Scanner(System.in);

        System.out.print("Enter Student Name: ");
        String name = sc.nextLine();

        System.out.print("Enter Roll Number: ");
        int rollNo = sc.nextInt();

        System.out.print("Enter Semester: ");
        int semester = sc.nextInt();

        System.out.print("Enter marks in English: ");
        int english = sc.nextInt();

        System.out.print("Enter marks in Maths: ");
        int maths = sc.nextInt();

        System.out.print("Enter marks in Science: ");
        int science = sc.nextInt();

        System.out.print("Enter marks in Computer: ");
        int computer = sc.nextInt();

        System.out.print("Enter marks in Social Studies: ");
        int social = sc.nextInt();

        int total = english + maths + science
                    + computer + social;

        double percentage = total / 5.0;

        String grade = percentage >= 90 ? "A+" :
                       percentage >= 80 ? "A" :
                       percentage >= 70 ? "B" :
                       percentage >= 60 ? "C" :
                       percentage >= 40 ? "D" : "Fail";

        System.out.println("\n========== REPORT CARD ==========");
        System.out.println("Student Name: " + name);
        System.out.println("Roll Number: " + rollNo);
        System.out.println("Semester: " + semester);

        System.out.println("---------------------------------");
        System.out.println("English: " + english);
        System.out.println("Maths: " + maths);
        System.out.println("Science: " + science);
        System.out.println("Computer: " + computer);
        System.out.println("Social Studies: " + social);

        System.out.println("---------------------------------");
        System.out.println("Total Marks: " + total + "/500");
        System.out.println("Percentage: " + percentage + "%");
        System.out.println("Grade: " + grade);

        System.out.println("=================================");

        sc.close();
    }
}
