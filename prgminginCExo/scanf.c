#include <stdio.h>

int main(void)
{
    int n, number, triangularN;
    printf("Waht triangular number do you want?");
    scanf("%i", &number);
    triangularN = 0;
    for(n = 1; n <= number; n++)
    {
        triangularN += n;
    }
    printf("Triangular Number %i is %i\n", number, triangularN);
    return 0;
}
