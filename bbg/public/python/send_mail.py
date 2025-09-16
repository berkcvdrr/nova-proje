from flask import Flask, request, render_template, render_template_string
import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
import os

app = Flask(__name__, template_folder=os.path.join(os.path.dirname(__file__), '../../pages'))

# Ayarlar
SMTP_SERVER = 'smtp.gmail.com'
SMTP_PORT = 587
EMAIL_USER = 'adnanberkcavdar@gmail.com'  # Buraya kendi e-posta adresinizi yazın
EMAIL_PASS = 'Ab10101981.'      # Gmail için uygulama şifresi kullanın

# E-posta gönderme fonksiyonu
def send_contact_mail(name, email, message):
    subject = 'Web Sitesi İletişim Formu'
    body = f'Ad Soyad: {name}\nE-posta: {email}\nMesaj: {message}'

    msg = MIMEMultipart()
    msg['From'] = EMAIL_USER
    msg['To'] = EMAIL_USER  # Kendinize gönderiyorsunuz
    msg['Subject'] = subject
    msg.attach(MIMEText(body, 'plain'))

    try:
        server = smtplib.SMTP(SMTP_SERVER, SMTP_PORT)
        server.starttls()
        server.login(EMAIL_USER, EMAIL_PASS)
        server.sendmail(EMAIL_USER, EMAIL_USER, msg.as_string())
        server.quit()
        return True
    except Exception as e:
        print('E-posta gönderilemedi:', e)
        return False

@app.route('/iletişim', methods=['GET', 'POST'])
def iletişim():
    if request.method == 'POST':
        name = request.form.get('name')
        email = request.form.get('email')
        message = request.form.get('message')
        success = send_contact_mail(name, email, message)
        if success:
            return render_template_string('<h2>Mesajınız başarıyla gönderildi!</h2>')
        else:
            return render_template_string('<h2>Mesaj gönderilemedi. Lütfen tekrar deneyin.</h2>')
    return render_template('iletişim.html')

@app.route('/send_mail', methods=['POST'])
def handle_form():
    return '', 404

if __name__ == '__main__':
    app.run(debug=True)
