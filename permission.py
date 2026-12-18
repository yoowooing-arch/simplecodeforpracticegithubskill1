#allow to get in or not it's up to your age.
user_name = input("Enter your full name: ")
age = int(input("Enter your age: "))

if age >= 18:
    #17 >= 18? False
    #18 >= 18? True
    #19 >= 18? True
    #16 >= 18? False
    print("Sccessfully")
else:
    print("Unsuccess.")
