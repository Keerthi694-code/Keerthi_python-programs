import re
s = "saikeerthi456laddu1234"
regx = "\\d+"
remove = re.findall(regx, s)
print(remove)

import re
s = "saikeerthi456laddu1234"
remove = re.split("456", s, )
print(remove)

#Extract all email addresses from a string.
import re
string = "contains test@gmail.com and python123@gmail.com"
pattern = re.findall(r'[a-zA-Z0-9.-/+_]+@[a-zA-z0-9.-]+[a-zA-z]', string)
print(pattern)

#r'[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}',

# Validate an email address using Regex.
import re
mail = "test12@gmail.com"
pattern = r'[a-zA-Z0-9.-/+_]+@[a-zA-z0-9.-]+[a-zA-z]'
if re.fullmatch(pattern, mail):
    print("valid emailaddress")
else:
    print("invalid emailaddress")    



# Extract mobile numbers from a string.

import re
mobile = "contains a 9704825604"
pattern=re.findall(r'\b[6-9]\d{9}\b', mobile)
print(pattern)



# Replace multiple spaces with a single space.



# Remove all special characters from a string.



# Extract all words starting with the letter 'A'.



# Find all words ending with 'ing'.



# Extract dates in DD-MM-YYYY format.



# Find duplicate words in a sentence.



# Extract IP addresses from a log file.

# Extract all numbers from a string.



# Find words containing exactly five characters.



# Extract words starting with a vowel.



# Find all uppercase letters in a string.



# Validate an Indian mobile number.




# Remove all digits from a string.



# Extract URLs from a sentence.

# Validate an IPv4 address.



# Extract HTTP status codes from server logs.



# Extract URLs from a text.



# Find consecutive repeated characters in a string.



# Extract usernames from email addresses.


