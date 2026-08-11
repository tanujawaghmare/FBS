gender = input('Enter gender (m/f):')
age = int(input('Enter age:'))

if(gender == 'f'):
    if(age >= 18):
        print('Girl is eligible for marriage.')
    else:
        print('Pahile padhai kar lo.')
else:
    if(age >= 21):
        print('Boy is eligible for marriage.')
    else:
        print('Pahle kama lo')
          