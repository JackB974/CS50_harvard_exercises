#include <stdio.h>
#include <cs50.h>
#include <ctype.h>
#include <string.h>

int POINTS[] = {1, 3, 3, 2, 1, 4, 2, 4, 1, 8, 5, 1, 3, 1, 1, 3, 10, 1, 1, 1, 1, 4, 4, 8, 4, 10};

int compute_score(string word);

int main(void)
{
    //Prompt word from players
    string word1 = get_string("Player 1: \n");
    string word2 = get_string("Player 2: \n");

    // calculate score
    /*  word1 compute score
        compute score for word2
    */
    // int score1 = compute_score(word1);

if( compute_score(word1) < compute_score(word2))
{
    printf("Player 2 wins!\n");
}
else if( compute_score(word1) > compute_score(word2))
{
    printf("Player 1 wins!\n");
}
else
{
    printf("Tie\n");
}
    //print result (player ... wins or tie)
}

int compute_score(string word)
{
    int score = 0;

    for (int i = 0; i < strlen(word); i++)
    {

        char letter = word[i];
        int position;

         if( letter >= 'a' && letter <= 'z')
         {

        position = letter - 'a';

         }

         else
         {
            position = letter - 'A';

         }
        int letterpoint = POINTS[position];
         score += letterpoint;

    }
    return score;

}

