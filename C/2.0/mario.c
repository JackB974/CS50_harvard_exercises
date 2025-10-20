#include <stdio.h>
#include <cs50.h>

void print_row(int space, int bricks);

int main(void)
{
    int n;
    do
    {
        n = get_int("Height: ");
    }
    while (n < 1);
/*
Print space n-1 followed by hastag = 1
Print space n-2 followed by hastag = 2
Print space n -3 followed by hastag = 3
... hastag = n
*/
    for (int k = 1 ; k <= n; k++)

        {
            print_row(n - k , k);
         }

 }

void print_row(int space, int bricks)
{
/*
Print space for space *
Print # bricks *
Print \n at the end to change line

*/
for (int i = 0; i < space; i++)

    {
        printf(" ");
    }

for (int j = 0; j < bricks; j++)

{
    printf("#");
}
printf("\n");


}

