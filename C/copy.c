#include <stdio.h>
#include <cs50.h>
#include <ctype.h>
#include <string.h>
#include <stdlib.h>

int main (void)
{
    char *s = get_string("s: ");
    char *t = malloc(strlen(s) + 1); // ==> strlen use to make sure t exist, to avoid a segmentation fault. malloc : Allocate memory for another string. + 1 = allocate one more space for \0 char

    for(int  i = 0, n = strlen(s); i <= n; i++) // ==> copy string int memory, including the null char (\0) with <= / notice we declare n = strlen and then do the loop over n. more efficient do strlen only once
    {
        t[i] = s[i];
    }
        t[0] = toupper(t[0]);


    printf("s: %s\n", s);
    printf("t: %s\n", t);
}
