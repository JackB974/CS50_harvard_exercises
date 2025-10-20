#include <stdio.h>
#include <cs50.h>

int main(void)
{
    float F = get_float("Temperature in Fahrenheit: ");
    float c = (F - 32) / 1.8;
    printf("Temperatre in degree is %f\n", c);

}
