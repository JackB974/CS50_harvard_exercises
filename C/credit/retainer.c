#include <cs50.h>
#include <stdio.h>

int main(void)
{
    long i = 4003600000000014;
    long last = i / 10;
    int secondtolast = (last % 10) *2;
    long thirdtolast = i / 100;
    int fourthtolast = (thirdtolast % 10) * 2;

    printf("%i, %i\n", secondtolast, fourthtolast);



}
