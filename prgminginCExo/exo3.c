#include <stdio.h>


int main(void)
{
    int n;

    printf("Tables of triangular number\n");
    printf("n       Triangualr number");
    printf("    \t    \n");

    for (n = 5; n <= 50; n += 5)
    {
            int triangularN = (n * (n + 1)) / 2;
        printf("%i\t%i\n", n, triangularN);
    }
}
