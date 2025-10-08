import time
import datetime 
import yagmail as yag

print("starting the data piepline" ,datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S"))
print("-"*100)

def send_email(to,subj,body):
    print("starting the data piepline" ,datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S"))
    print("-"*100)
    """
    send email using gmail App password
    """
    my_email = "sadikiyassine743@gmail.com"
    password = "bwrn togm bxwn ebnd"
    sender = yag.SMTP(my_email,password)
    sender.send(
        to=to,
        subject=subj,
        contents=body)
    print("_"*100)
    print("email sent successefuly")

send_email("yassinesad31@gmail.com","testing github actions",f"hey we are just testing the github actions this email is sent in {datetime.datetime.now().strftime('%Y-%m-%d %H:%M:%S')} ")



