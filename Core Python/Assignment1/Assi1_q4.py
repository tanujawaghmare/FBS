# Write a program to enter P, T, R and calculate simple Interest.

P = float(input('Enter Principal:'))
R = float(input('Enter Rate:'))
T = float(input('Enter Time:'))


SI = (P*R*T)/100
print('Simple Interest =',SI)