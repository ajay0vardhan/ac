/* =========================================================
   SIMPLE SIEVE
   ========================================================= */
class SimpleSieve {
    public static void main(String[] args) {
        int n = 20;
        boolean[] prime = new boolean[n + 1];

        for (int i = 2; i <= n; i++)
            prime[i] = true;

        for (int p = 2; p * p <= n; p++)
            if (prime[p])
                for (int i = p * p; i <= n; i += p)
                    prime[i] = false;

        for (int i = 2; i <= n; i++)
            if (prime[i])
                System.out.print(i + " ");
    }
}

/* =========================================================
   EULER PHI FUNCTION
   ========================================================= */
class EulerPhi {
    public static void main(String[] args) {
        int n = 12, result = n;

        for (int p = 2; p * p <= n; p++) {
            if (n % p == 0) {
                while (n % p == 0)
                    n /= p;
                result -= result / p;
            }
        }

        if (n > 1)
            result -= result / n;

        System.out.println(result);
    }
}

/* =========================================================
   REMAINDER THEOREM
   ========================================================= */
class Remainder {
    public static void main(String[] args) {
        int a = 1, b = 2, c = 3, x = 4;
        int result = a * x * x + b * x + c;
        System.out.println("Remainder = " + result);
    }
}

/* =========================================================
   TOGGLE CASE
   ========================================================= */
class Toggle {
    public static void main(String[] args) {
        char c = 'a';

        if (Character.isLowerCase(c))
            System.out.println(Character.toUpperCase(c));
        else
            System.out.println(Character.toLowerCase(c));
    }
}

/* =========================================================
   BINARY PALINDROME
   ========================================================= */
class BinaryPalindrome {
    public static void main(String[] args) {
        int n = 9;
        String b = Integer.toBinaryString(n);
        String r = new StringBuilder(b).reverse().toString();
        System.out.println(b.equals(r));
    }
}

/* =========================================================
   ALICE APPLE FIELD
   ========================================================= */
import java.util.*;

class AliceApple {
    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);
        int apple = sc.nextInt();
        int cnt = 0, sum = 0;

        while (sum < apple) {
            cnt++;
            sum += (12 * cnt * cnt);
        }

        System.out.println(8 * cnt);
    }
}

/* =========================================================
   STROBOGRAMMATIC NUMBER
   ========================================================= */
class Strobogrammatic {
    public static void main(String[] args) {
        String s = "69"; // change input if needed
        String r = "";

        for (int i = s.length() - 1; i >= 0; i--) {
            char c = s.charAt(i);

            if (c == '0') r += '0';
            else if (c == '1') r += '1';
            else if (c == '8') r += '8';
            else if (c == '6') r += '9';
            else if (c == '9') r += '6';
            else {
                System.out.println("Not Strobogrammatic");
                return;
            }
        }

        if (s.equals(r))
            System.out.println("Strobogrammatic Number");
        else
            System.out.println("Not Strobogrammatic");
    }
}

/* =========================================================
   CHINESE REMAINDER THEOREM (SIMPLE)
   ========================================================= */
class SimpleCRT {
    public static void main(String[] args) {
        // x % 3 = 2, x % 5 = 3, x % 7 = 2
        int[] a = {2, 3, 2};
        int[] m = {3, 5, 7};

        int x = 1;
        while (true) {
            if (x % m[0] == a[0] &&
                x % m[1] == a[1] &&
                x % m[2] == a[2]) {
                System.out.println("The smallest x is: " + x);
                break;
            }
            x++;
        }
    }
}

/* =========================================================
   DOORS TOGGLE PROBLEM
   ========================================================= */
class DoorToggle {
    public static void main(String[] args) {
        boolean[] doors = new boolean[101]; // ignore index 0

        for (int person = 1; person <= 100; person++) {
            for (int door = person; door <= 100; door += person) {
                doors[door] = !doors[door];
            }
        }

        for (int i = 1; i <= 100; i++) {
            if (doors[i])
                System.out.println("Door " + i + " is OPEN");
        }
    }
}
