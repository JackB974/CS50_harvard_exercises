#include <cs50.h>
#include <stdio.h>

int main(void)
{
    // get size of grid
   int n;
   do
   {
    n = get_int("Size: ");
   }
   while (n < 1);
    for (int i = 0; i < n; i++)

    // print size of grid
    {
        for (int j = 0; j < n; j++)
        {
            printf("#");
        }
        printf("\n");
    }
}
