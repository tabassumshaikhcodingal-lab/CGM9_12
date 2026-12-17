
import java.util.Scanner;

public class Main {
    public static void main(String[] args) {

        Scanner sc = new Scanner(System.in);

        try {
            System.out.print("Enter first number: ");
            int num1 = sc.nextInt();

            System.out.print("Enter second number: ");
            int num2 = sc.nextInt();

            int result = num1 / num2;

            System.out.println("Result of Division: " + result);
        }

        catch (ArithmeticException e) {
            System.out.println("Error: Cannot divide by zero!");
        }

        catch (java.util.InputMismatchException e) {
            System.out.println("Error: Please enter valid integer numbers!");
        }

        catch (Exception e) {
            System.out.println("An unexpected error occurred: " + e);
        }

        finally {
            System.out.println("Program execution completed.");
            sc.close();
        }
    }
}
