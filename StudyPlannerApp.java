import java.util.ArrayList;
import java.util.Scanner;

class StudyTask {
    int day;
    String title;
    String status; // Not started / In progress / Done

    StudyTask(int day, String title) {
        this.day = day;
        this.title = title;
        this.status = "Not started";
    }

    @Override
    public String toString() {
        return "Day " + day + " | " + title + " | " + status;
    }
}

public class StudyPlannerApp {

    static ArrayList<StudyTask> tasks = new ArrayList<>();

    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);

        // Sample syllabus (you can change this for any subject)
        tasks.add(new StudyTask(1, "Setup + Hello World"));
        tasks.add(new StudyTask(2, "Variables + Data Types"));
        tasks.add(new StudyTask(3, "if/else + switch"));

        while (true) {
            System.out.println("\n--- Study Planner ---");
            System.out.println("1. View plan");
            System.out.println("2. Add task");
            System.out.println("3. Update status");
            System.out.println("4. Exit");
            System.out.print("Choose: ");

            int choice = readInt(sc);

            if (choice == 1) {
                viewPlan();
            } else if (choice == 2) {
                addTask(sc);
            } else if (choice == 3) {
                updateStatus(sc);
            } else if (choice == 4) {
                System.out.println("Bye!");
                break;
            } else {
                System.out.println("Invalid choice.");
            }
        }

        sc.close();
    }

    static void viewPlan() {
        if (tasks.isEmpty()) {
            System.out.println("No tasks yet.");
            return;
        }
        for (int i = 0; i < tasks.size(); i++) {
            System.out.println((i + 1) + ". " + tasks.get(i));
        }
    }

    static void addTask(Scanner sc) {
        System.out.print("Enter day number: ");
        int day = readInt(sc);

        System.out.print("Enter topic/title: ");
        String title = sc.nextLine();

        tasks.add(new StudyTask(day, title));
        System.out.println("Added.");
    }

    static void updateStatus(Scanner sc) {
        viewPlan();
        if (tasks.isEmpty()) return;

        System.out.print("Select task number to update: ");
        int index = readInt(sc) - 1;

        if (index < 0 || index >= tasks.size()) {
            System.out.println("Invalid task number.");
            return;
        }

        System.out.println("1. Not started");
        System.out.println("2. In progress");
        System.out.println("3. Done");
        System.out.print("Choose status: ");
        int s = readInt(sc);

        if (s == 1) tasks.get(index).status = "Not started";
        else if (s == 2) tasks.get(index).status = "In progress";
        else if (s == 3) tasks.get(index).status = "Done";
        else System.out.println("Invalid status.");
    }

    static int readInt(Scanner sc) {
        while (true) {
            String line = sc.nextLine();
            try {
                return Integer.parseInt(line.trim());
            } catch (Exception e) {
                System.out.print("Enter a number: ");
            }
        }
    }
}
