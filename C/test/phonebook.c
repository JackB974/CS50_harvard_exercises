#include <stdio.h>
#include <cs50.h>

int main(void)
{
    string name = get_string("Name: ");
    int age = get_int("Age: ");
    string phonenumber = get_string("Phone number: ");
    printf("Name: %s\nAge: %i\nPhone number: %s\n", name, age, phonenumber);
}
