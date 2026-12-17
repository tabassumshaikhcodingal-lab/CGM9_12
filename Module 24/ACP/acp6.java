
import java.util.Scanner;

// User-defined exception classes

class InvalidMenuException extends Exception {
    InvalidMenuException(String message) {
        super(message);
    }
}

class MinimumBalanceException extends Exception {
    MinimumBalanceException(String message) {
        super(message);
    }
}

class InvalidAmountException extends Exception {
    InvalidAmountException(String message) {
        super(message);
    }
}

class InsufficientBalanceException extends Exception {
    InsufficientBalanceException(String message) {
        super(message);
    }
}

class AccountNotFoundException extends Exception {
    AccountNotFoundException(String message) {
        super(message);
    }
}

public class Main {

    static double balance = 0;
    static boolean accountCreated = false;

    public static void main(String[] args) {

        Scanner sc = new Scanner(System.in);
        int choice;

        System.out.println("================================");
        System.out.println("  WELCOME TO CODINGAL BANKING");
        System.out.println("================================");

        do {
            System.out.println("\n----- BANKING MENU -----");
            System.out.println("1. Open Account");
            System.out.println("2. Deposit Money");
            System.out.println("3. Withdraw Money");
            System.out.println("4. Check Balance");
            System.out.println("5. Exit");

            try {
                System.out.print("Enter your choice: ");

                choice = sc.nextInt();

                if (choice < 1 || choice > 5) {
                    throw new InvalidMenuException(
                        "Invalid menu choice! Please select 1 to 5."
                    );
                }

                switch (choice) {

                    case 1:
                        if (accountCreated) {
                            System.out.println(
                                "Account already exists!"
                            );
                            break;
                        }

                        System.out.print(
                            "Enter opening balance: "
                        );

                        double openingBalance = sc.nextDouble();

                        if (openingBalance < 1000) {
                            throw new MinimumBalanceException(
                                "Minimum opening balance must be Rs.1000."
                            );
                        }

                        if (openingBalance <= 0) {
                            throw new InvalidAmountException(
                                "Opening balance must be positive."
                            );
                        }

                        balance = openingBalance;
                        accountCreated = true;

                        System.out.println(
                            "Account created successfully!"
                        );
                        System.out.println(
                            "Your balance is Rs." + balance
                        );
                        break;

                    case 2:
                        if (!accountCreated) {
                            throw new AccountNotFoundException(
                                "Please open an account first."
                            );
                        }

                        System.out.print(
                            "Enter deposit amount: "
                        );

                        double deposit = sc.nextDouble();

                        if (deposit <= 0) {
                            throw new InvalidAmountException(
                                "Deposit amount must be positive."
                            );
                        }

                        balance += deposit;

                        System.out.println(
                            "Money deposited successfully!"
                        );
                        System.out.println(
                            "Available balance: Rs." + balance
                        );
                        break;

                    case 3:
                        if (!accountCreated) {
                            throw new AccountNotFoundException(
                                "Please open an account first."
                            );
                        }

                        System.out.print(
                            "Enter withdrawal amount: "
                        );

                        double withdraw = sc.nextDouble();

                        if (withdraw <= 0) {
                            throw new InvalidAmountException(
                                "Withdrawal amount must be positive."
                            );
                        }

                        if (withdraw > balance) {
                            throw new InsufficientBalanceException(
                                "Insufficient balance!"
                            );
                        }

                        balance -= withdraw;

                        System.out.println(
                            "Money withdrawn successfully!"
                        );
                        System.out.println(
                            "Remaining balance: Rs." + balance
                        );
                        break;

                    case 4:
                        if (!accountCreated) {
                            throw new AccountNotFoundException(
                                "Please open an account first."
                            );
                        }

                        System.out.println(
                            "Current Balance: Rs." + balance
                        );
                        break;

                    case 5:
                        System.out.println(
                            "Thank you for using Codingal Banking Services!"
                        );
                        break;
                }

            }

            catch (InvalidMenuException e) {
                System.out.println("Error: " + e.getMessage());
            }

            catch (MinimumBalanceException e) {
                System.out.println("Error: " + e.getMessage());
            }

            catch (InvalidAmountException e) {
                System.out.println("Error: " + e.getMessage());
            }

            catch (InsufficientBalanceException e) {
                System.out.println("Error: " + e.getMessage());
            }

            catch (AccountNotFoundException e) {
                System.out.println("Error: " + e.getMessage());
            }

            catch (java.util.InputMismatchException e) {
                System.out.println(
                    "Error: Please enter numbers only!"
                );
                sc.nextLine();
                choice = 0;
            }

            finally {
                System.out.println(
                    "Thank you for choosing Codingal Banking Services."
                );
            }

        } while (choice != 5);

        sc.close();
    }
}
