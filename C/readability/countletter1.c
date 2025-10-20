#include <cs50.h>
#include <stdio.h>
#include <ctype.h>
#include <string.h>

int main(void)
{
    // Prompt for user's name
    string name = get_string("Name: ");

    // Count number of characters up until '\0' (aka NUL)
  int n = 0;
    int lenght = strlen(name);
    int total = 0;

for(int i = 0; i<lenght; i++)
{


        if(isblank(name[i]))
        {
total = (n++) + 1;
        }

}

    printf("%i\n", n);
}
