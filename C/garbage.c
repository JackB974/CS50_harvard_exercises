#include <stdio.h>

int main(void)
{
    int scores[1024];
    for(int i = 0; i < 1024; i++)
    {
        printf("%i\n", scores[i]);
    }
}
/* when printing this out we notice not all values are 0. Indeed there are a lot of other values, garbage values,*/
