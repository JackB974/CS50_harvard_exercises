#include <stdio.h>
#include <cs50.h>

void print_row(int length);

int main (void)
{
    int height = get_int("Height: ");
    for (int i = 0; i < height; i++)
    {
        print_row(i + 1);
    }
    print_row (height);
}

void print_row(int length)
{
    for (int i = 0; i < length; i++)
    {
        printf("#");
    }
printf("\n");
}
