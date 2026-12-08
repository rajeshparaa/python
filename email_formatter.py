#email
#username
#domain

email=input("enter your email:")

cleaned_email=email.strip().lower()

index=cleaned_email.find("@")

#slicing
username=cleaned_email[:index]
domain=cleaned_email[index+1:]

print("Username:",username)
print("domain:",domain)
