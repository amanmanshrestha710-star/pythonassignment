# user=int(input('enter your age:'))
# while True:
#     if user<18:
#         print('you are a minor')
#     elif 18<=user<=60:
#         print('you are an adult')
#     elif user>60:
#         print('you are a senior citizen')
#     user_input=input('enter your age or type stop to end:')
#     if user_input=='stop':
#         break
#     else:
#         user=int(user_input)

# # while True:
# #     vechicle=input('enter the name of vehicle:')
# #     if vechicle!='bus':
# #         print('waiting')
# #     else:
# #         print('finally the wait is over')
#         break

# while True:
#     fruit=input('enter the fruit name:')
#     if fruit=='apple':
#         print('you got it')
#         break
#     else:
#         print('try again')


# while True:
#     password=input('Enter the password:')
#     if password=='open sesame':
#         print('access granted')
#         break
#     else:
#         print('wrong password.Try again')

# ratings=['4+', '9+', '12+', '17+', '4+', '12+', '4+', '9+', '17+', '12+', '4+', '17+']
# content_ratings={}
# i=0
# while i<len(ratings):
#     if ratings[i] in content_ratings:
#         content_ratings[ratings[i]]=content_ratings.get(ratings[i],0)+1
#     else:
#         content_ratings[ratings[i]]=1
#     i+=1
# print(content_ratings)3



# attempts=0
# while attempts<3:
#     username=input('enter your username:')
#     password=input('enter your password:')
#     if username=='admin' and password=='1234':
#         print('login successful')
#         break
#     else:
#         attempts+=1
#         print('invalid credentials, try again')


# current_floor = 1
# print("Elevator starting on floor 1")

# while True:
#     try:
#         target = int(input("Enter destination floor (0 to exit): "))

#         if target == 0:
#             print("Thank you for using the elevator. Goodbye!")
#             break

#         if target > current_floor:
#             print("Going up...")
#         elif target < current_floor:
#             print("Going down...")
#         else:
#             print("You are already on floor", current_floor)

#         # Update current floor
#         current_floor = target
#         print("Current floor:", current_floor)

#     except ValueError:
#         print("Invalid input! Please enter a number.")


# secret_word = "python"

# while True:
#     guess = input("Guess the secret word (type 'quit' to exit): ").lower()

#     if guess == "quit":
#         print("You exited the game. Goodbye!")
#         break

#     if guess == secret_word:
#         print("Congratulations, you guessed the word!")
#         break
#     else:
#         print("Incorrect, try again.")
