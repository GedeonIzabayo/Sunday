
#NOT FROM MY WORK 100%. AI helped.

username = input("Enter username: ")
password = input("Enter password: ")
otp_input = input("Enter OTP code: ")

if not otp_input.isdigit():
    print("Access denied. OTP must be a number ")
else:
    otp_input = int(otp_input)

    if username != "admin":
        print("Access denied. Incorrect user name")

    elif password != "1234":
        print("Access deinied. Incorrect password")

    elif otp_input < 100 or otp_input > 999:
        print("Access denied. OTP munst be a 3-digits number")

    elif otp_input % 2 != 0:
        print("Access denied .OTP must be even")

    else:
        print("Login successful")



#those are what i was able to write:

# username = input("Enter username: ")
# password = input("Enter password: ")
# otp = input("Enter OTP code: ")



# if username != "admin":
#     print("Access denied. Incorrect user name")

# elif password != "1234":
#     print("Access deinied. Incorrect password")

# elif otp < 100 or otp > 999:
#     print("Access denied. OTP munst be a 3-digits number")

# elif otp % 2 != 0:
#     print("Access denied .OTP must be even")

# else:
#     print("Login successful")