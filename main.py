class notification:
    def send(self, message):
        print(f"Sending notification: {message}")

class EmailNotification(notification):
    def send(self, message):
        print(f"Email sent: {message}")

class SMSNotification(notification):
    def send(self, message):
        print(f"SMS sent: {message}")

class PushNotification(notification):
    def send(self, message):
        print(f"Push sent: {message}")

Notifications = [
    EmailNotification(),
    SMSNotification(),
    PushNotification()
]

for n in Notifications:
    n.send("Exam starts soon.")