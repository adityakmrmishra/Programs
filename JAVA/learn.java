package JAVA;
import java.util.Scanner;

class Demo
{
int a;
int b;
// public static void buffer(int a, int b) {
//     System.out.println("a and b" + a,b);
// }
}
class learn 
{
    public static void main(String[] args) {
        Scanner input = new Scanner(System.in);
        float a, b;
        a = input.nextFloat();
        b = input.nextFloat();
        System.out.println("Sum = " + (a + b));
        input.close();

        Demo obj = new Demo();
        obj.a = 39;
        obj.b = 89;
        System.out.println(obj.a + obj.b);
    }
}
