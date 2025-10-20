#include <stdio.h>
#include <stdlib.h>

int main(void)
{
    char *s = malloc(4); // preallocate a certain amount of memory for a string otherwise (without malloc or any other means of allocating memory the program will not run)
    if(s == NULL)
    {
        return 1;
    }
    printf("s: ");
    scanf("%s", s); // no use for & here because s is a string.
    printf("s: %s\n", s);
    free(s);
    return 0;
}
