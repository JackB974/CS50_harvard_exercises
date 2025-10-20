#include <cs50.h>
#include <ctype.h>
#include <math.h>
#include <stdio.h>
#include <string.h>

int count_letters(string text);
int count_words(string text);
int count_sentences(string text);

int main(void)
{
    // Prompt user for text

    string text = get_string("Text: ");

    // Count number of letters, words, and sentences in text
    float letters = count_letters(text);
    float words = count_words(text);
    float sentences = count_sentences(text);
    float L = (letters / words) * 100.;
    float S = (sentences / words) * 100.;

    float index = 0.0588 * L - 0.296 * S - 15.8;
    int reading_level = round(index);

    if (reading_level < 1)
    {
        printf("Before Grade 1\n");
    }
    else if (reading_level > 16)
    {
        printf("Grade 16+\n");
    }
    else
    {
        printf("Grade %i\n", reading_level);
    }

    /*
    Compute Coleman-Liau index
    Print grade level
    */
}

int count_letters(string text)
{
    int total_letters = 0;
    int lenght = strlen(text);

    for (int i = 0; i < lenght; i++)
    {

        if (isalpha(text[i]))
        {
            total_letters++;
        }
    }
    return total_letters;
}

// return number of letters
//  Array
// For loop
//  use isalpha(string text) ==> don't count space and punctuation

int count_words(string text)
{
    int space = 1;
    int total_words = 0;
    int total_space = 0;
    int lenght = strlen(text);

    for (int i = 0; i < lenght; i++)
    {
        if (isspace(text[i]))
        {
            total_space = space++;
        }
        total_words = total_space + 1;
    }
    return total_words;
}

// count number of spaces + 1
// spaces = 32 in ASCII
// Return number of words

int count_sentences(string text)
{
    int total_sentences = 0;
    int lenght = strlen(text);

    for (int i = 0; i < lenght; i++)
    {
        if (text[i] == '.' || (text[i]) == '?' || (text[i]) == '!')
        {
            total_sentences++;
        }
    }
    return total_sentences;
    // Return numbers of sentences
}
