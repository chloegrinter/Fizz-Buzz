

def FizzBuzz():
    num = ' '
    while num not in range(int(1),int(100)):
        num=int(input('Input a Numbers from 1-100 '))
        if num == 1:
            i=2
            for i in range(2,100):
               num = (input(' ')
                    if int(i)%3 == 0:
                      if num == 'fizz':
                        
                   
                        print('Error, answer is Fizz, continue ')
                    elif int(num)%5 == 0 and num == 'buzz':
                        print(' ')
                    elif int(num)%3 == 0 and num != 'buzz':
                        print('Error, answer is Buzz, continue ')
                                
            
                    
        



FizzBuzz()
