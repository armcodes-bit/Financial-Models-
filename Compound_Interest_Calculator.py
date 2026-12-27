print('Welcome to the Compound intrest calculator')
P = float(input('Enter your starting amount: '))
R = float(input('Enter your intrest rate: '))/100
T = float(input('Enter the time period in years: '))
N = float(input('Enter the amount of times the intrest is compounded per year: '))
A = P * (1 + (R / N))**(N * T)
print('Your final amount is: ', round(A,2))