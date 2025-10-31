#Random number generator 
#Author: Suryansh Musunuru 

#Importing the necessary libraries 
import numpy as np 
from collections import Counter 
from scipy.stats import chisquare 

#Function to generate random numbers using the Linear Congruence Method
def linear_congruence_method(m=9): 
    seed=6 #Any number between 0 and 9
    n=100 #Number of random numbers in 1st sequence
    a= 7 #Multiplier 
    c =4 #Increment 
    random_numbers_1=[] 
    random_numbers_2=[] 
    random_numbers_1.append(seed)
    for i in range(n): 
        random_numbers_1.append(((a*random_numbers_1[i-1])+c)%m) #As per the formula 
    print("sequence 1:", random_numbers_1)
    seed=random_numbers_1[n-1] 
    block_size=10 #Dividing the sequence into blocks of size 10 
    rows, cols=(10, block_size)
    block=[[0 for i in range(cols)] for j in range(rows)]
    print("sequence 1 divided into blocks of size 10")
    for i in range(rows):  
        block[i]=random_numbers_1[(i*block_size):((i+1)*block_size)]
        print("Block", i+1, ":" ,block[i])  
    #Generating the second sequence 
    for i in range(0,10):
        random_numbers_2.append(block[i][seed]) 
        seed=(a*seed+c)%m 
    print("sequence 2:", random_numbers_2) 
    chi_square, p=chi_square_test(random_numbers_2,m) 
    print("Chi-square value:", chi_square) 
    print("p-value:",p)
    #Performing the hypothesis test 
    if p>0.05: 
        print("The sequence appears to be random") 
    else: 
        print("The sequence does not appear to be random") 

#Performing Chi-square test 
def chi_square_test(sequence,m): 
    frequencies=Counter(sequence) #Count the number of times each number appears in the sequence 
    observed_frequencies=[frequencies.get(i,0) for i in range(m)] #Observed frequencies of each number in the sequence
    expected_frequency=sum(observed_frequencies)/m #Assuming uniform distribution 
    expected_frequencies=[expected_frequency]*m #Expected frequencies of each number in the list 
    print("Observed frequencies:", observed_frequencies)
    print("Expected frequencies:", expected_frequencies)
    chi_stat, p_value=chisquare(observed_frequencies, expected_frequencies) 
    return chi_stat, p_value 

linear_congruence_method() 
