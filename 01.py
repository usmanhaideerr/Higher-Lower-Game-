import random
import data
import logo
import os
print(f"\n \n {logo.heigh_lower}")
score = 0
def display_accountInfo(account):
    
    name = account["name"]
    description = account["description"]
    country = account["country"]
    return f"{name} , a {description}, from  {country} "

def crheck_answe(guess,follower_count_1,follower_count_2):
    if follower_count_1 < follower_count_2:
        if guess == 1:
            return False
        else:
            return True
    else:
        if guess == 1:
            return True
        else:
            return False
        
continue_flag = True
acount_2 =random.choice(data.game_database_data)

while continue_flag:

        acount_1 =acount_2
        acount_2 =random.choice(data.game_database_data)
        while acount_1 == acount_2:
                acount_2 =random.choice(data.game_database_data)


        print(f"Compare 1:  {display_accountInfo(acount_1)}")
        print(logo.vs)
        print(f"Compare 2:  {display_accountInfo(acount_2)}")
        guess =int(input("who has more followers? Type 1 or 2:  "))
        follower_count_1 = acount_1["follower_count"]
        follower_count_2 = acount_2["follower_count"]

        is_correct=crheck_answe(guess, follower_count_1,follower_count_2)
        os.system("cls")
        print(f"\n \n {logo.heigh_lower}")
        if is_correct:
            score += 1
            print(f"you are right. your score is:  {score}")
        else:
            print(f"you are wrong . your final score is :  {score}")
            continue_flag = False