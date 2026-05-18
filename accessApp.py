#import subprocess

#script to open safari

#subprocess.run(["open", "-a","Safari"])


import smtplib
import random
from email.message import EmailMessage
import time
import os

# --- Gmail SMTP Configuration ---
SMTP_SERVER = 'smtp.gmail.com'
SMTP_PORT = 587
SMTP_USERNAME = 'kristian.kc.0@gmail.com'  # Your Gmail address
SMTP_PASSWORD = 'tlpi lsrw butr euao'  # Store securely

TO_EMAIL = 'ventas@kctechcompany.zohodesk.com'  # Your Zoho Desk email address
# Mail to test
#'ventas@kctechcompany.zohodesk.com'
# ventas@kctechcompany.zohodesk.com
# support@felipevazquez3t0.zohodesk.com
# ventas@techstorekc.xyz

# --- Mock Data ---
senders = [
    ("Alice Johnson", "alice.j@gmail.com"),
    ("Bob Chen", "bob.chen99@yahoo.com"),
    ("Samantha West", "samwest@hotmail.com"),
    ("Juan Martinez", "juan.mtz@outlook.com"),
    ("Michael Smith", "michael.smith@gmail.com"),
    ("Linda Brown", "linda.brown@yahoo.com"),
    ("Carlos Ramirez", "c.ramirez@outlook.com"),
    ("Emma Davis", "emma.davis@gmail.com"),
    ("Oliver White", "oliver.white@hotmail.com"),
    ("Sophia Wilson", "sophia.wilson@gmail.com"),
    ("Ethan Taylor", "ethan.taylor@yahoo.com"),
    ("Isabella Moore", "isabella.moore@outlook.com"),
    ("Liam Harris", "liam.harris@gmail.com"),
    ("Mia Clark", "mia.clark@hotmail.com"),
    ("Noah Lewis", "noah.lewis@yahoo.com"),
    ("Ava Walker", "ava.walker@gmail.com"),
    ("James Hall", "james.hall@outlook.com"),
    ("Emily Young", "emily.young@gmail.com"),
    ("Benjamin King", "ben.king@hotmail.com"),
    ("Chloe Scott", "chloe.scott@gmail.com"),
    ("Daniel Green", "daniel.green@yahoo.com"),
    ("Natalie Adams", "natalie.adams@outlook.com"),
    ("Matthew Baker", "matthew.baker@gmail.com"),
    ("Zoe Carter", "zoe.carter@hotmail.com"),
    ("Ryan Mitchell", "ryan.mitchell@yahoo.com"),
    ("Ella Perez", "ella.perez@outlook.com"),
    ("David Roberts", "david.roberts@gmail.com"),
    ("Megan Turner", "megan.turner@hotmail.com"),
    ("Lucas Collins", "lucas.collins@yahoo.com"),
    ("Hannah Evans", "hannah.evans@gmail.com"),
    ("Andrew Stewart", "andrew.stewart@outlook.com"),
    ("Lily Morris", "lily.morris@gmail.com"),
    ("Jacob Rogers", "jacob.rogers@hotmail.com"),
    ("Grace Reed", "grace.reed@yahoo.com"),
    ("Nathan Cook", "nathan.cook@gmail.com"),
    ("Sofia Bell", "sofia.bell@outlook.com"),
    ("Evan Murphy", "evan.murphy@gmail.com"),
    ("Madison Bailey", "madison.bailey@hotmail.com"),
    ("Oliver Cox", "oliver.cox@yahoo.com")
]

subjects = [
      "¿Podrían enviarme una cotización para su producto premium?",
    "¿Cuál es el precio por volumen si compro más de 100 unidades?",
    "Estoy interesada en una demostración, ¿cuándo podríamos agendarla?",
    "¿Tienen algún descuento por pronto pago?",
    "¿Pueden enviar más información sobre los planes disponibles?",
    "¿Cómo funciona el proceso de instalación del producto?",
    "Estoy comparando opciones, ¿qué diferencia a su empresa de la competencia?",
    "¿Ofrecen financiamiento o pagos a plazos?",
    "¿Cuál es el tiempo de entrega estimado una vez realizada la compra?",
    "¿Pueden personalizar el producto según nuestras necesidades?",
    "¿Qué garantías ofrecen con la compra?",
    "Estoy interesado en revender su producto, ¿qué requisitos hay?",
    "¿Pueden enviarme una presentación comercial con precios?",
    "¿Cuál es el proceso para convertirse en distribuidor autorizado?",
    "¿Ofrecen soporte técnico incluido en el precio?",
    "¿Pueden visitarnos para evaluar nuestras necesidades y hacer una propuesta?",
    "¿Qué métodos de pago aceptan?",
    "¿Pueden enviarme referencias de clientes actuales?",
    "¿El envío está incluido en el precio cotizado?",
    "¿Tienen un catálogo digital disponible para revisar?"
]

messages = [
    "Hola, estoy interesada en conocer el precio del paquete premium. ¿Podrían enviarme una cotización detallada? Gracias.",
    "Buenos días, estoy evaluando comprar grandes cantidades. ¿Qué descuentos manejan por volumen?",
    "Hola, me gustaría agendar una demo para ver cómo funciona su plataforma en vivo.",
    "Hola, me interesa saber si tienen alguna promoción si realizo el pago anticipado.",
    "Buenas tardes, estoy revisando sus opciones. ¿Me podrían compartir una tabla comparativa de planes?",
    "Hola, quisiera conocer los pasos que debo seguir para instalar su solución una vez que se adquiere.",
    "Estoy analizando varias opciones y me gustaría saber qué los hace destacar frente a sus competidores.",
    "Hola, quisiera saber si ofrecen alguna opción de financiamiento o pagos mensuales.",
    "Buen día, estoy considerando su producto, pero necesito saber el tiempo de entrega estimado.",
    "Hola, nuestro negocio tiene ciertas particularidades. ¿Ofrecen personalización del producto?",
    "Buenas tardes, me gustaría saber qué tipo de garantía ofrecen para asegurar mi inversión.",
    "Hola, soy distribuidor y me interesa su producto. ¿Tienen programa de partners o revendedores?",
    "Agradecería mucho si pudieran compartirme una presentación o brochure con precios actualizados.",
    "Hola, estoy interesado en comercializar su producto. ¿Qué pasos debo seguir para ser distribuidor?",
    "Estoy evaluando el costo-beneficio. ¿El soporte técnico está incluido o tiene un costo adicional?",
    "Hola, ¿es posible que un representante nos visite para conocer nuestro caso y cotizar una solución?",
    "Quisiera saber si aceptan tarjetas de crédito, transferencias bancarias u otros métodos.",
    "Hola, me ayudaría mucho ver referencias o casos de éxito con empresas similares a la nuestra.",
    "Hola, me gustaría confirmar si el precio que me compartieron incluye el costo del envío.",
    "Buen día, ¿podrían compartirme su catálogo de productos o servicios en formato digital?"
]


def send_mock_email():
    sender_name, sender_email = random.choice(senders)
    subject = random.choice(subjects)
    body = random.choice(messages)

    msg = EmailMessage()
    msg['From'] = f"Tech Store KC <{SMTP_USERNAME}>"  # Authenticated sender
    msg['To'] = TO_EMAIL
    msg['Subject'] = subject
    msg['Reply-To'] = f"{sender_name} <{sender_email}>"  # Simulated sender
    msg.set_content(f"{body}\n\n--\nSimulated by {sender_name} ({sender_email})")

    try:
        with smtplib.SMTP(SMTP_SERVER, SMTP_PORT) as server:
            server.starttls()
            server.login(SMTP_USERNAME, SMTP_PASSWORD)
            server.send_message(msg)
        print(f"✔ Sent: '{subject}' (Reply-To: {sender_email})")
    except Exception as e:
        print(f"✖ Failed to send email: {e}")

if __name__ == "__main__":
    for _ in range(40):  # Send 40 mock emails
        send_mock_email() 
        time.sleep(1)
