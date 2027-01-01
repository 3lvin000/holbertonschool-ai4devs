#include <stdio.h>
#include <assert.h>

/**
 * is_even - checks whether a number is even
 * @n: the number to check
 *
 * Return: 1 if n is even, 0 otherwise
 */
int is_even(int n)
{
	if (n % 2 == 0)
		return (1);
	return (0);
}

int main(void)
{
	int i;

	assert(is_even(2) == 1);
	assert(is_even(0) == 1);
	assert(is_even(7) == 0);
	assert(is_even(-4) == 1);
	for (i = 1; i <= 6; i++)
		printf("%d is %s\n", i, is_even(i) ? "even" : "odd");
	return (0);
}
