class Notification:

     def send(self,message):
          print("sending notification",message)

class Email(Notification):
     def send(self, message):
          print("sending notification via email",message)

class whatsapp(Notification):
     def send(self, message):
          print("sending notifiction via wa",message)


email_instance = Email() 

email_instance.send("you have an interview tommorrow")

wa_instance = whatsapp()

wa_instance.send("you have an interview tomorrow")