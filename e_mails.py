import smtplib
import imaplib
import email
from email.MIMEText import MIMEText
from email.MIMEMultipart import MIMEMultipart


class WorkingWithEmail:

    def __init__(self, login_mail, password,
                 GMAIL_SMTP="smtp.gmail.com",
                 GMAIL_IMAP="imap.gmail.com"):
        self.login_mail = login_mail
        self.password = password
        self.smtp = GMAIL_SMTP
        self.imap = GMAIL_IMAP
        self.header = None

    def send_message(self, recipients, subject, message):
        # send message
        msg = MIMEMultipart()
        msg['From'] = self.login_mail
        msg['To'] = ', '.join(recipients)
        msg['Subject'] = subject
        msg.attach(MIMEText(message))

        ms = smtplib.SMTP(self.smtp, 587)
        # identify ourselves to smtp gmail client
        ms.ehlo()
        # secure our email with tls encryption
        ms.starttls()
        # re-identify ourselves as an encrypted connection
        ms.ehlo()

        ms.login(self.login_mail, self.password)
        ms.sendmail(self.login_mail, ms, msg.as_string())

        ms.quit()
        # send end

    def recieve_message(self):
        # recieve email message
        mail = imaplib.IMAP4_SSL(self.imap)
        mail.login(self.login_mail, self.password)
        mail.list()
        mail.select("inbox")
        criterion = '(HEADER Subject "%s")' % self.header if self.header \
            else 'ALL'
        result, data = mail.uid('search', None, criterion)
        assert data[0], 'There are no letters with current header'
        latest_email_uid = data[0].split()[-1]
        result, data = mail.uid('fetch', latest_email_uid,
                                '(RFC822)')
        raw_email = data[0][1]
        email_message = email.message_from_string(raw_email)
        mail.logout()
        # end recieve


if __name__ == '__main__':
    login_mail = 'login@gmail.com'
    password = 'qwerty'
    my_mail = WorkingWithEmail(login_mail, password)

    subject = 'Subject'
    recipients = ['vasya@email.com', 'petya@email.com']
    message = 'Message'
    my_mail.send_message(recipients, subject, message)

    my_mail.recieve_message()
