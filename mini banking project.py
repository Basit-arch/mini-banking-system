
users = {}

print('===================================================')
print('                WELCOME TO ABC BANK')
print('===================================================')

while True:

    print('MENU')
    print('1. New User Registration')
    print('2. Existing User Login')
    print('3. Exit')

    choice = int(input('Enter your choice: '))

    # NEW USER REGISTRATION
    if choice == 1:

        print('REGISTRATION FOR ACCOUNT')

        name = input('Enter your name: ')
        email = input('Enter your email: ')
        password = input('Enter your password: ')
        confirm_password = input('Confirm your password: ')
        Mpin = input('Create your Mpin: ')
        Confirm_Mpin = input('Re-enter your Mpin: ')

        if '@' not in email or '.' not in email:
            print('Invalid email Address!')

        elif email in users:
            print('User already registered!')

        elif password != confirm_password:
            print('Password does not match!')

        elif Mpin != Confirm_Mpin:
            print('Mpin does not match!')
        elif not Mpin.isdigit() or len(Mpin) != 4:
           print('MPIN must contain exactly 4 digits!')

        else:
            users[email] = {
                'name': name,
                'password': password,
                'mpin': Mpin,
                'balance': 0,
                'transactions': [],
                'deposit':0,
                'withdraw': 0,

            }

            print('Registration Successful!')
            print('Welcome', name)

    # EXISTING USER LOGIN
    
    elif choice == 2:

        print('USER LOGIN')

        email = input('Enter your email: ')
        password = input('Enter your password: ')

        if email in users and users[email]['password'] == password:

          print('Login Successful!')
          print('Welcome', users[email]['name'])

          while True:

             print('====== ABC BANK DASHBOARD ======')
             print('1. My Profile')
             print('2. Check Balance')
             print('3. Deposit Money')
             print('4. Withdraw Money')
             print('5. Transaction History')
             print('6. Change MPIN')
             print('7. Logout')

             dash_choice = int(input('Enter your choice: '))

             if dash_choice == 1:
                print('My Profile')
                print('Name:', users[email]['name'])
                print('Email:', email)

             elif dash_choice == 2:
                print('Check Balance')
                print('Your Current Balance:', users[email]['balance'])

             elif dash_choice == 3:
                print('Deposit Money')
                amount = float(input('Enter deposit amount: '))

                if amount > 0:
                   users[email]['balance'] += amount
                   print('Deposit Successful!')
                   print('New Balance:', users[email]['balance'])
                   users[email]['transactions'].append(f'Deposited: ₹{amount}')

                else:
                    print('Invalid Amount!')

             elif dash_choice == 4:
                print('Withdraw Money')
                amount = float(input('Enter withdrawal amount : '))

                if amount > 0 and  amount <= users[email]['balance']:
                   users[email]['balance'] -= amount
                   print('withdrawal Successful!')
                   print('New Balance:', users[email]['balance'])
                   users[email]['transactions'].append(f'Withdrawn: ₹{amount}')
                else:
                   print('Insufficient Balance !')

             elif dash_choice == 5:
                print('Transaction History')
                if users[email]['transactions']:
                  for transaction in users[email]['transactions']:
                    print(transaction)
                else:
                    print('No Transactions Found!')

             elif dash_choice == 6:
                print('Change MPIN')
                old_mpin = input('Enter your old MPIN: ')

                if old_mpin == users[email]['mpin']:
                   print('Old MPIN Verified!')

                   
                   new_mpin = input('Enter your new MPIN: ')
                   confirm_mpin = input('Confirm your new MPIN: ')

                   if new_mpin == confirm_mpin:
                       if new_mpin.isdigit() and len (new_mpin)==4:
                          users[email]['mpin'] = new_mpin
                          print('MPIN Changed Successfully!')
                       else:
                          print('MPIN must contain exactly 4 digits!')
                   else:
                       print('New MPIN does not match!')
                      
                else:
                   print('Incorrect Old MPIN!')

             elif dash_choice == 7:
                print('Logout')
                break

             else:
                print('Invalid Choice!')

            
        else:
           print('Invalid Email or Password!')
        


    elif choice == 3:
        print('Thank you for visiting!')
        break
    else:
        print('Invalid Choice!')
