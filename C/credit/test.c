#include <cs50.h>
#include <stdio.h>

void print_name (long length);

int main(void)
{
    long c;
    do
    {
      c = get_long ("Card number: ");
    }
    while ( c < 4000000000000 || c >= 5600000000000000);

    print_name(c);
}

void print_name (long length)
{

if ( 4000000000000 >= length || length < 5000000000000 || 4000000000000000 >= length || length < 5000000000000000)
    {
        printf("VISA\n");
    }

    else if ( 340000000000000 >= length || length < 350000000000000 || 370000000000000 >= length || length < 380000000000000)
    {
        printf("AMEX\n");
    }

    else if (5100000000000000 >= length || length < 5600000000000000)
    {
        printf("MASTERCARD\n");
    }
    else
    {
        printf("INVALID\n");
    }
 }
