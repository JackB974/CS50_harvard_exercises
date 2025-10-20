#include <stdio.h>
#include <cs50.h>
#include <string.h>
#include <stdlib.h>

int main(void)
{
    //open csv file
    FILE *file = fopen("phonebook.csv", "a"); // can do either "r" to read "w" to write or "a" to append (add)
    if(!file)
    {
        return 1;
    }

    // get name and num number
    char *name = get_string ("Name: ");
    char *number = get_string("Number: ");

    //print to file
    fprintf(file, "%s,%s\n", name, number);

    //close file
    fclose(file);
}
