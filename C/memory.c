#include <stdio.h>
#include <cs50.h>
#include <stdlib.h>

// this code has been made to try the Valgrind command line / at first was x[1], x[2], x[3] without free(s) wich led to 33(or !) not being called because we attributed it to a 4 palce in array
// even tough we asked for a malloc of size 3/ Furthermore because we didn't free(x) there was a memory leak.

int main(void)
{
    int *x = malloc(3 * sizeof(int));
    x[0] = 72;
    x[1] = 73;
    x[2] = 33;

    free(x);
}
