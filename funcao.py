import smtplib
from email.mime.text import MIMEText

def validar_senha(senha: str):
    if not senha:
            return False

    maiuscula = minuscyula = numero = especial = False

    for s in senha:
        if s.isupper():
            maiuscula = True
        elif s.islower():
            minuscyula = True
        elif s.isdigit():
            numero = True
        elif not s.isalnum():
            especial = True

    if len(senha) < 8 or len(senha)  > 12:
        return False

    if not (maiuscula and minuscyula and numero and especial):
        return False
    return True

def enviando_email(destinatario, assunto, mensagem):
    user = "mariaeduarda.muniz0804@gmail.com"
    senha = " fkvh zoyg pujv wjzq"

    msg = MIMEText(mensagem)
    msg['Subject'] = assunto
    msg['From'] = user
    msg['To'] = destinatario

    server = smtplib.SMTP('smtp.gmail.com', 587)
    server.starttls()
    server.login(user, senha)
    server.send_message(msg)
    server.quit()