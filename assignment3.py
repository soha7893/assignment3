user_name = "soha kamal"
pass_word = "1993"
user_role = "moderator"
user_name = input ("enter username: ")
if user_name == "soha kamal":
    pass_word = input ( "enter your pass word: ")
    if pass_word == "1993" :
        if user_role == "admin" :
            print ("Wwlcome Admin")
        elif user_role == "moderator" :
            print ( "Welcome Moderator")
        elif user_role == "user" :
            print ("Welcome User")
        else :
            print ("Unknown role")
    else:
        print ( " Wrong password")
else:
    print ("User not found")

    