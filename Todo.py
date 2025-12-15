database = []
while True:
        print('''
        1. Add a todo
        2. Delete a todo
        3. Mark completed
        4. Clear all todo
        5. View todo
        #. Exit
        ''')
        choice = input('Your choice: ')
        if choice == '1':
                todo = input('Add your todo: ')
                todo.strip
                mark = {
                        'todo': todo,
                        'completed': False
                }
                database.append(mark)
                print('todo added successfuly')
                if todo == '':
                        print('You need to add a todo')
                else:
                        continue
                
        elif choice == '2':
                no = 1
                for y in database:
                        print(f'{no}.{y}')
                        no +=1
                choose = int(input('Your activity number: '))
                if not choose:
                        print('enter a number')
                pp = choose - 1
                database.pop(pp)
                print('deleted successfully')
        elif choice =='3':
                num = int(input('complete todo number: '))
                if num > len(database) or num < 1:
                        print('Invalid todo number')
                        continue
                database[num-1]['completed']=True
                print((database[num-1]),'is marked completed')
        elif choice == '4':
                database.clear()
                print('Todo all cleared')
        elif choice =='5':
                no = 1
                for y in database:
                        print(f'{no}.{y}')
                        no +=1
        elif choice == '#':
                print('goodbye')        
                exit()





