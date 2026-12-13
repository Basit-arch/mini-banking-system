print('===================================================')
print('                WELCOME TO ABC BANK')
print('===================================================')

print('1. New User Registration ')
print('2. Existing User Login')
print('3. Exit')

choice=int(input('Enter your choice : '))

if choice==1:
    print('New User Registration')
elif choice==2:
    print('Existing User Login')
elif choice==3:
    print('Thank you for visiting !')
else:
    print('Invalid Choice')

if choice==1:

    name=input('Enter your name : ')
    email=input('Enter your email : ')
    password=input('Enter your password : ')
    confirm_password=input('Enter your confirm password : ')

    if '@' not in email or '.' not in email:
       print('Invalid email Address!')

    if password != confirm_password:
       print('Password does not match!')

    if '@' in email and '.' in email and password == confirm_password:
       print('Registration Successful!')
       print('Welcome', name)






    