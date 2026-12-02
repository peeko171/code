#include <stdio.h>
#include <math.h>
double a,b;
int main() {printf("x, /, - or +\n");
char calcoption;
double c;
scanf("%c", &calcoption);
if (calcoption == 'x') {
scanf("%lf%lf", &a,&b);
c = a*b;
printf("%lf\n", c);
} else if (calcoption == '/') {
scanf("%lf%lf", &a, &b);
c = a/b;
printf("%lf\n", c);
} else if (calcoption == '+') {
scanf("%lf%lf", &a, &b);
c = a+b;
printf("%lf\n", c);
} else if (calcoption == '-') {
scanf("%lf%lf", &a, &b);
c = a-b;
printf("%lf\n", c);
}
}
