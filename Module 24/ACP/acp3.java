
class Vehicle {
    void displaySpeed(int gear, boolean brake) {
        System.out.println("Vehicle Speed");
    }
}

class Car extends Vehicle {

    @Override
    void displaySpeed(int gear, boolean brake) {

        int speed = 0;

        if (brake) {
            speed = 0;
        }
        else {
            switch (gear) {
                case 1:
                    speed = 20;
                    break;

                case 2:
                    speed = 40;
                    break;

                case 3:
                    speed = 60;
                    break;

                case 4:
                    speed = 80;
                    break;

                case 5:
                    speed = 100;
                    break;

                default:
                    System.out.println("Invalid Gear!");
                    return;
            }
        }

        System.out.println("Current Gear: " + gear);
        System.out.println("Brakes Applied: " + brake);
        System.out.println("Vehicle Speed: " + speed + " km/hr");
    }
}

public class Main {
    public static void main(String[] args) {

        Vehicle v = new Car();

        System.out.println("---- Vehicle 1 ----");
        v.displaySpeed(1, false);

        System.out.println("\n---- Vehicle 2 ----");
        v.displaySpeed(3, false);

        System.out.println("\n---- Vehicle 3 ----");
        v.displaySpeed(4, true);

        System.out.println("\n---- Vehicle 4 ----");
        v.displaySpeed(5, false);
    }
}
