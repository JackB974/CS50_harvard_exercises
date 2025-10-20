#include <stdio.h>


int main(void)
{
    int n;
    printf("Tables of n and n2\n");
    printf("n       n^2");
    printf("    \t    \n");

    for (n = 1; n < 11; n++)
    {
        printf("%2i\t%3i\n",n, n * n);
    }
}
