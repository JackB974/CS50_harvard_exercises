#include <stdio.h>
#include <cs50.h>
#include <string.h>
#include <ctype.h>
#include <stdlib.h>

int ALPHA_INDEX[] = {0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26,};

bool only_digits(string s);
char rotate(char c, int n);

int main(int argc, string argv[])
{
     if(argc == 2)
     {
        bool digit_check = only_digits(argv[1]);
        if(digit_check)
        {
            printf("Usage: ./caesar key\n");
            return 1;
        }
        else
        {
            int argv_string = atoi(argv[1]);
            string text = get_string("Plaintext: \n");
            char lenght = strlen(text);
            printf("ciphertext: ");
            for(int i = 0;  i < lenght; i++)
            {
                text[i] = rotate(text[i], argv_string); // Careful here == don't forget text[i] ==> at frist i was doing the rotate but i was not assigning it to the original text thus not changing my plaintext.
                printf("%c", text[i]);
           }
           printf("\n");
        }
     }
     else
     {
        printf("Usage: ./caesar key\n");
        return 1;
     }
}

bool only_digits(string s)
{
    int lenght = strlen(s);
    for(int i = 0; i < lenght; i++)
    {
        if(isdigit(s[i]))
        {
            return false;
        }
    }
    return true;
}

char rotate(char c, int n)
{
/*  ==> Careful to the position of my lines of code/ At first i didn't get my non alpha char because i was returning first my rotate char which was also applied to non alpha car,
thus the following ispunct and isblank lines were not put into effect as they were already changed by my rotation codes/ puting them first allows the code to first look for non alpha and
return them as they are before rotate takes palce */

 if(ispunct(c))
    {
        return c;
    }
    if(isblank(c))
    {
        return c;
    }

    int position = 0;
    int new_char = 0;

  if( c >= 'a' && c <= 'z')
         {
            position = c - 'a';
         }
   else if(c >= 'A' && c <= 'Z')
         {
            position = c - 'A';
         }
    int indexposition = ALPHA_INDEX[position]; // ==> placing my new char in the alphabeticla index i created
    int rotation = (indexposition + n) % 26 ; // ==> the new position in my index
    char base = islower(c)? 'a' : 'A'; // ==> if c is a lwoer case '?' true assigne 'a' but if c is a lwoer case false ':' assigne 'A' ==> base meaning ASCII
    char rotate_char = base + rotation; // ==> the new char will be the rotation but applied to the ASCII base or i rotate and then go abck to ASCII
    return rotate_char;

// How am i going to keep non alpha char and return them as they are????????????????????????????????????
}







