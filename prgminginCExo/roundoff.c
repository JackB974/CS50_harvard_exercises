#include <stdio.h>

int main(void)
{
    const int i = 996;
    const int j = 4;
    int r = i + j - i % j;
    printf("%i\n", r);
}
