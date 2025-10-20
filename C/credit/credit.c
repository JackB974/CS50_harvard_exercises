#include <stdio.h>
#include <cs50.h>
#include <string.h>
#include <stdlib.h>

void checksum(string card);
void lenght (string lenght);

int main(void)
{
    long c;
    do
    {
      c = get_long ("Card number: ");

    }
    while ( c < 0 );

    char card_number[16];
    sprintf(card_number, "%ld", c);
    checksum(card_number);
 lenght(card_number);

}

void checksum(string card)
{
    int sumodd = 0;
    int sumeven = 0;
    int total = 0;
    int lenght = strlen(card);

    for (int i = 0; i < lenght; i++)
    {
      //
        if ( i % 2 == 0)
            {
              int number2;
              int digit;
              number2 = (card[strlen(card) - i -1] - '0');
              digit = number2 % 10;
              sumeven += digit;
            }
            else
            {
                int number;
                int first_digit;
                int second_digit;
                number = (card[strlen(card) - i - 1] - '0') * 2;
                first_digit = number % 10;
                second_digit = number /10;

                sumodd += (first_digit + second_digit);
            }


     }

       total = sumodd + sumeven;

           if( total % 10 != 0)
           {
             printf("INVALID\n");
             exit(0);
           }


  }




void lenght (string lenght) // Mieux nommer variable
{
    if (strlen(lenght) == 15 && lenght[0] - '0' == 3 && (lenght[1] - '0' == 4 || lenght[1] - '0' == 7) )
    {
      printf("AMEX\n");
    }

    else if (strlen(lenght) == 16 && lenght[0] - '0' == 4)
    {
        printf("VISA\n");
    }
    else if (strlen(lenght) == 13 && lenght[0] - '0' == 4)
    {
      printf("VISA\n");
    }
    else if (strlen(lenght) == 16 && lenght[0] - '0' == 5 && ( lenght[1] - '0' > 0 && lenght[1] - '0' < 6))
    {
      printf("MASTERCARD\n");

    }
    else
    {
        printf("INVALID\n");
    }
}

