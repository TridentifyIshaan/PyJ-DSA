/*
> Date Created: 23/04/2026 
> Dates of Update: 07/12/2026
> Author: Ishaan Rastogi
> Purpose: To print an inverted pyramid
> Operating System: This is only for Windows & Mac OS, it may or may not work on other OS
> Program Status: 100% Working
*/

import java.util.Scanner;

class J7 {
    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);
        System.out.println("Enter the number of rows in the pyramid: ");
        int n = sc.nextInt();
        for (int i = 1; i <= n; i++) {
            for (int j = 1; j <= i - 1; j++) {
                System.out.print("  ");
            }
            for (int k = 1; k <= 2 * (n - i) + 1; k++) {
                System.out.print("* ");
            }
            System.out.println();
        }
    }
}
