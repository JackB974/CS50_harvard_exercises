#include <cs50.h>
#include <stdio.h>

int calculate_quarters(int c);
int calculate_dimes(int c);
int calculate_nickels(int c);
int calculate_pennies(int c);

int main(void)
{
    int c;
    {
        c = get_int("Cashed owned: ");
    }
    while (c < 0)
        ;

    int quarters = calculate_quarters(c);
    c = c - (quarters * 25);
    // {
    //   printf(" Quarters: %i", quarters);     // other version to know exactly what is due
    //  }

    int dimes = calculate_dimes(c);
    c = c - (dimes * 10);
    //    {
    //      printf(" Dimes: %i", dimes);  // other version to know exactly what is due
    //}

    int nickels = calculate_nickels(c);
    c = c - (nickels * 5);
    //  {
    //    printf(" Nickels: %i", nickels);  // other version to know exactly what is due
    // }

    int pennies = calculate_pennies(c);
    c = c - (pennies * 1);
    //  {
    //    printf(" Pennies: %i", pennies);   // other version to know exactly what is due
    // }
    // printf("\n");

    int due = quarters + dimes + nickels + pennies;
    {
        printf("%i\n", due);
    }
}

int calculate_quarters(int c)
{
    int quarters = 0;
    while (c >= 25)
    {
        quarters++;
        c = c - 25;
    }
    return quarters;
}

int calculate_dimes(int c)
{
    int dimes = 0;
    while (c >= 10)
    {
        dimes++;
        c = c - 10;
    }
    return dimes;
}

int calculate_nickels(int c)
{
    int nickels = 0;
    while (c >= 5)
    {
        nickels++;
        c = c - 5;
    }
    return nickels;
}

int calculate_pennies(int c)
{
    int pennies = 0;
    while (c >= 1)
    {
        pennies++;
        c = c - 1;
    }
    return pennies;
}
