#include <stdio.h>

int main(void)
{
    int n, number, triangularN, counter;
    for(counter = 1; counter <= 5; counter++)
    {
        printf("What triangular number do u want?");
        scanf("%i", &number);
        triangularN = 0;

        for(n = 1; n <= number; n++)
            triangularN+= n;

        printf("Triangular number %i is %i\n", number, triangularN);

    }
    return 0;
}
