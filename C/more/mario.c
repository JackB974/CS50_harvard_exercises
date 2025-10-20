#include <cs50.h>
#include <stdio.h>

void print_row(int space, int bricks, int bricks2);

int main(void)
{
    int n;
    do
    {
        n = get_int("Height: ");
    }
    while (n < 1 || n > 8);

    for (int k = 1; k <= n; k++)

    {
        print_row(n - k, k, k);/* I use n and k because steadyspace and bricks2 depends only on the previous loop*/
    }
}

void print_row(int space, int bricks, int bricks2)
{

    for (int i = 0; i < space; i++)

    {
        printf(" ");
    }

    for (int j = 0; j < bricks; j++)

    {
        printf("#");
    }

    printf("  ");

    for (int m = 0; m < bricks2; m++)

    {
        printf("#");
    }

    printf("\n");
}
