
class Cube {
    private double side;

    public void setSide(double side) {
        this.side = side;
    }

    public double getSide() {
        return side;
    }

    public double calculateVolume() {
        return side * side * side;
    }
}

class Cuboid {
    private double length;
    private double breadth;
    private double height;

    public void setDimensions(double length, double breadth, double height) {
        this.length = length;
        this.breadth = breadth;
        this.height = height;
    }

    public double calculateVolume() {
        return length * breadth * height;
    }
}

class Cylinder {
    private double radius;
    private double height;

    public void setDimensions(double radius, double height) {
        this.radius = radius;
        this.height = height;
    }

    public double calculateVolume() {
        return 3.14 * radius * radius * height;
    }
}

public class Main {
    public static void main(String[] args) {

        // Creating Cube object
        Cube c = new Cube();
        c.setSide(5);

        System.out.println("Volume of Cube: " +
                           c.calculateVolume());

        // Creating Cuboid object
        Cuboid cb = new Cuboid();
        cb.setDimensions(4, 5, 6);

        System.out.println("Volume of Cuboid: " +
                           cb.calculateVolume());

        // Creating Cylinder object
        Cylinder cy = new Cylinder();
        cy.setDimensions(3, 7);

        System.out.println("Volume of Cylinder: " +
                           cy.calculateVolume());
    }
}
