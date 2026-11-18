#include <stdio.h>
char let, eep, he;
int oh;
int main()
{
printf("input a letter, number then a letter:");
scanf("%c%d%c%c", &let, &oh, &eep, &he);
printf("char: %c\n", let);
printf("char2: %c\n", he);
printf("ascii: %d\n", let);
printf("num: %d\n", oh);
printf("ascii2: %d\n", he);
}
