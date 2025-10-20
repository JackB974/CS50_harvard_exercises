#include <stdio.h>
#include <cs50.h>

void print_clum(int height);

int main (void)
{
     int h = get_int ("height: ");

    print_clum(h);
    }

void print_clum(int height)
{
    for(int i = 0; i <= height; i++)
    {
        printf("#\n");
    }
}
