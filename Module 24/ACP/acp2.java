
class Wonder {
    void display() {
        System.out.println("Seven Wonders of the World:");
    }
}

class GreatWall extends Wonder {
    @Override
    void display() {
        System.out.println("1. Great Wall of China - China");
    }
}

class Petra extends Wonder {
    @Override
    void display() {
        System.out.println("2. Petra - Jordan");
    }
}

class ChristRedeemer extends Wonder {
    @Override
    void display() {
        System.out.println("3. Christ the Redeemer - Brazil");
    }
}

class MachuPicchu extends Wonder {
    @Override
    void display() {
        System.out.println("4. Machu Picchu - Peru");
    }
}

class ChichenItza extends Wonder {
    @Override
    void display() {
        System.out.println("5. Chichen Itza - Mexico");
    }
}

class Colosseum extends Wonder {
    @Override
    void display() {
        System.out.println("6. Colosseum - Italy");
    }
}

class TajMahal extends Wonder {
    @Override
    void display() {
        System.out.println("7. Taj Mahal - India");
    }
}

public class Main {
    public static void main(String[] args) {

        Wonder w;

        w = new GreatWall();
        w.display();

        w = new Petra();
        w.display();

        w = new ChristRedeemer();
        w.display();

        w = new MachuPicchu();
        w.display();

        w = new ChichenItza();
        w.display();

        w = new Colosseum();
        w.display();

        w = new TajMahal();
        w.display();
    }
}
