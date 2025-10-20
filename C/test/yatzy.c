#include <stdio.h>
#include <cs50.h>
#include <stdbool.h>

int main(void)
{
int dice = 1;

while (dice <= 6)
 {
  if (dice < 6) {
    printf("No Yatzy\n");
  } else {
    printf("Yatzy!\n");
  }
dice = dice + 1;
}
}
