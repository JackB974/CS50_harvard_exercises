#include <stdio.h>

void swap(int *a, int *b);

int main(void)
{
    int x = 1;
    int y  = 2;

    printf(" X is %i; y is %i\n", x, y);
    swap(&x, &y);
    printf("X is %i; y is %i\n", x, y);
}

void swap(int *a, int *b)
{
    int tmp = *a;
    *a = *b;
    *b = tmp;
}
/*
Value passed by references and not by value. the addresses of a and b are provided to the function (with *).  therefore the swap functions knows were to make changes to the actual a and b
of the main function (use of & on swap x and y) == swap on the addresses of x and y which are the locations of a and b of swap function.
*/
