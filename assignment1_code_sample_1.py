import os
import pymysql
from urllib.request import urlopen
import smtplib
from email.message import EmailMessage

## set variables in windows environment
## set DB_HOST = mydatabase.com
## set DB_USER = admin
## set DB_PASSWORD = secret123
## retrieve these information using getenv

db_config = {
    'host': os.getenv('DB_HOST'),
    'user': os.getenv('DB_USER'),
    'password': os.getenv('DB_PASSWORD')
}

def get_user_input():
    user_input = input('Enter your name: ')
    return user_input


##user input is passed directly to a system command , which can be result in command injection attacks. Alternative methods or libraries should be used.
## use email libraries to ensure user input is handled as data rather than executable code.
def send_email(to, subject, body):
    ##os.system(f'echo {body} | mail -s "{subject}" {to}')
    ## create new email object
    myMessage = EmailMessage()
    ## put user input body content in new message object body
    myMessage.set_content(body)
    ## subject to message body
    myMessage[ 'Subject' ] = subject
    ## email sender
    myMessage[ 'From' ] = 'example@rrc.ca'
    ## email receiver
    myMessage[ 'To' ] = to


## simply use secured
def get_data():
    ## instead of using insecure api, use secured and certified
    ##url = 'http://insecure-api.com/get-data'
    url = 'http://secure-api.com/get-data'
    data = urlopen(url).read().decode()
    return data

def save_to_db(data):
    ## have placeholder instead of using user input directly which can result in 
    ## injection
    query = f"INSERT INTO mytable (column1, column2) VALUES (%s,%s)"
    try:
        connection = pymysql.connect(**db_config)
        cursor = connection.cursor()
        ## parameterized queries rather than insert untrusted user data into SQL directly
        ## passing variable separately which database driver safely escapes the data.
        cursor.execute(query, (data, "Another Value"))
        connection.commit()
    except Exception as e:
        print(e)

    cursor.close()
    connection.close()

if __name__ == '__main__':
    user_input = get_user_input()

    ## validation to see if name is inserted
    if not user_input:
        print("Name cannot be empty")
    
    ## validation to see if name contains other than alphabet
    if not user_input.isalpha():
        print("Name only contain letters")
    data = get_data()
    save_to_db(data)
    send_email('admin@example.com', 'User Input', user_input)
