# Random number generator 

## Author: Suryansh Musunuru 

The goal of this assignment is to implement a random number generator to create a sequence of random numbers and let this sequence be n1, n2,... . Now, from this sequence, choose the first 
ten digits and randomly pick a number, call it m1, and then choose the next ten and pick 
a number, calling it m2 and so on. We must validate the sequence m1, m2, ... and test 
for ‘randomness’.  

## Running the code: 

This code was written in Python. 

You must have a compiler to run this code. 

You must also install the NumPy and SciPy libraries(for chi square test). 

## This code has the following functions: 

### linear_congruence_method: 

Generates the two sequences with the initial seed fixed as 6. The multiplier and increment are also fixed. The seed for the second sequence is taken as the last number in the first sequence. We then call the chi_square_test function, and pass the second sequence through it. We obtain the chi stat and p values. We us ethe p value to perform the hypothesis test. We are dealing with numbers between 0 and 9. 

### chi_square_test: 

We count the number of occurences of each number in the second sequence. We also count the expected frequency of each number. We assume that they are in a uniform distribution. We use the formula for mean in the uniform distribution. We then obtain the chi stat and the p value, which the function returns. 

## Validating the output: 

The output can be validated by using the values of p and consulting with the chi-square distribution table. Calculating the chi-square value from the observed and expected values using the following formula can also be done: 
chi^{2}=sum (O(i)-E(i))^{2}/E(i), 
where
O(i)=observed value
E(i)=expected value. 

