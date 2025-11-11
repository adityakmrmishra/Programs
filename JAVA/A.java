package JAVA;

class A{
    int a;
    public int b;
    private int c;
    protected int d;
    public void sum(){
        System.out.print("sum");
    }

    public void add(){
        System.out.print("add");
    }
    private void sub(){
        System.out.print("sub");
    }
    protected void mul(){
        System.out.print("mul");
    }
}

class B extends A{
    int x;
    public void pp(){
        System.out.print("pp");
    }
}

class C extends B{
    
}



class MainClass
{
    final public static void main(String[] args) 
    {
        C b2 = new C();
        A a2 = new B();
        A a3 = new C();
        A a4 = new A();

        a4.a = 200;
        // a4.c = 300;
        a4.sum();
        b2.sum();
        a3.add();
        // a4.sub();
        
    }
}