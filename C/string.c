#include <stdio.h>
#include <cs50.h>
#include <string.h>

int main(void)
{
    string s = get_string("Input: ");
    printf("Ouput: ");

    // ==> code to print out each character of a string
    for (int i= 0, n = strlen(s); i < n; i++) // n = strlen(s) same as initialasing int lenght = strlen(s) before the loop
    {
        printf("%c", s[i]);
    }
    printf("\n");
}
