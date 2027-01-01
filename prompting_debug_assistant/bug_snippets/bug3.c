#include <stdio.h>

/**
 * is_even - checks whether a number is even
 * @n: the number to check
 *
 * Return: 1 if n is even, 0 otherwise
 */
int is_even(int n)
{
	if (n & 1 == 0)
		return (1);
	return (0);
}

int main(void)
{
	int i;

	for (i = 1; i <= 6; i++)
		printf("%d is %s\n", i, is_even(i) ? "even" : "odd");
	return (0);
}
