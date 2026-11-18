#include <stdio.h>
#include <math.h>
double a,b;
int main() {
printf("hello this is calc\n");
printf("x, /, - or +\n");
char calcoption;
double c;
scanf("%c", &calcoption);
if (calcoption == 'x') {
printf("input first number to multiply, then second number\n");
scanf("%lf%lf", &a,&b);
c = a*b;
printf("%lf\n", c);
} else if (calcoption == '/') {
printf("input first number to divide, then second number\n");
scanf("%lf%lf", &a, &b);
c = a/b;
printf("%lf\n", c);
} else if (calcoption == '+') {
printf("input first number to add, then second number\n");
scanf("%lf%lf", &a, &b);
c = a+b;
printf("%lf\n", c);
} else if (calcoption == '-') {
printf("input first number to subtract, then second number\n");
scanf("%lf%lf", &a, &b);
c = a-b;
printf("%lf\n", c);
}
}
