
import java.util.Scanner;
import java.util.Arrays;

public class Main {
    public static void main(String[] args) {

        Scanner sc = new Scanner(System.in);

        String[] names = {
            "Amit", "Rahul", "Priya",
            "Neha", "Sneha", "Rohan"
        };

        System.out.print("Enter the name to search: ");
        String searchName = sc.nextLine();

        // Lambda expression to search the name
        boolean found = Arrays.stream(names)
                .anyMatch(name -> name.equalsIgnoreCase(searchName));

        if (found) {
            System.out.println(searchName + " is found in the array.");
        }
        else {
            System.out.println(searchName + " is not found in the array.");
        }

        sc.close();
    }
}
