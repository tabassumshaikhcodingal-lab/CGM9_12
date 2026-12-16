
import java.util.Scanner;

// Parent Class
class Calculator {
    int a, b;

    void getNumbers(int x, int y) {
        a = x;
        b = y;
    }
}

// Child Class 1
class Addition extends Calculator {
    void add() {
        System.out.println("Addition = " + (a + b));
    }
}

// Child Class 2
class Subtraction extends Addition {
    void subtract() {
        System.out.println("Subtraction = " + (a - b));
    }
}

// Child Class 3
class Multiplication extends Subtraction {
    void multiply() {
        System.out.println("Multiplication = " + (a * b));
    }
}

// Child Class 4
class Division extends Multiplication {
    void divide() {
        if (b != 0) {
            System.out.println("Division = " + ((double) a / b));
        } else {
            System.out.println("Cannot divide by zero!");
        }
    }
}

// Main Class
public class acp5 {
    public static void main(String[] args) {

        Scanner sc = new Scanner(System.in);

        // Creating object of lowest child class
        Division obj = new Division();

        System.out.print("Enter first number: ");
        int num1 = sc.nextInt();

        System.out.print("Enter second number: ");
        int num2 = sc.nextInt();

        obj.getNumbers(num1, num2);

        System.out.println("\n----- CALCULATOR -----");
        System.out.println("1. Addition");
        System.out.println("2. Subtraction");
        System.out.println("3. Multiplication");
        System.out.println("4. Division");

        System.out.print("Enter your choice: ");
        int choice = sc.nextInt();

        switch (choice) {

            case 1:
                obj.add();
                break;

            case 2:
                obj.subtract();
                break;

            case 3:
                obj.multiply();
                break;

            case 4:
                obj.divide();
                break;

            default:
                System.out.println("Invalid choice!");
        }

        sc.close();
    }
}
