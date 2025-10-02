from flask import Flask, render_template, request, redirect, url_for, flash
from flask_mail import Mail, Message

app = Flask(__name__)
app.secret_key = "PonemeMasNotaProfeQueMeEsforceMucho"

# Configuración Flask-Mail
app.config['MAIL_SERVER'] = 'smtp.gmail.com'
app.config['MAIL_PORT'] = 587
app.config['MAIL_USE_TLS'] = True
app.config['MAIL_USE_SSL'] = False
app.config['MAIL_USERNAME'] = 'auxiliar2001auxiliar@gmail.com'       
app.config['MAIL_PASSWORD'] = 'keus gbep jodi ncsr'         
app.config['MAIL_DEFAULT_SENDER'] = 'auxiliar2001auxiliar@gmail.com'

mail = Mail(app)

# El diccionario
usuarios = []

@app.route('/')

def main():
    info_evento = { 
    "nombre": "MTB TANDIL",  #
    "organizador": "Club Social y Deportivo Unidos por el Deporte", #
    "fecha": "24 de Octubre de 2025", #
    "horario": "8am", #
    "lugar": "Tandil, Buenos Aires", #
    "modalidad": {1: {"nombre": "corto" ,"distancia": "30km"}, #
            2: {"nombre": "largo" ,"distancia": "80km"}} 
    }
    return render_template('index.html', info_evento=info_evento)

@app.route('/registration', methods=["GET", "POST"])

def registration():
    if request.method == "POST":
        nombre = request.form["nombre"].strip()
        correo = request.form["Mail"].strip()
        dni = request.form["Dni"].strip()
        modalidad = request.form.get("modalidad")

        if not nombre or not correo or not dni or not modalidad:
            flash("❌ Es necesario llenar el formulario.")
            return redirect(url_for("registration"))

        # Guardar en el diccionario (lista de usuarios)
        usuarios.append({"nombre": nombre, "Mail": correo, "Dni": dni, "modalidad": modalidad})
   
        try:  

            msg = Message(subject="Confirmación de inscripción",
                          recipients=[correo],  # Se lo mandamos al alumno
                          body=f"""
Hola {nombre},

Tus datos de inscripción fueron recibidos correctamente:

Correo: {correo}
DNI: {dni}
Modalidad: {modalidad}

¡Gracias por inscribirte, te esperamos!
""") 
            mail.send(msg)

            flash("✅ Datos guardados y correo enviado correctamente.")
        except Exception as e:
            flash(f"⚠️ Datos guardados, pero ocurrió un error al enviar el correo: {e}")

        return redirect(url_for("registration"))

    return render_template('registration.html')

if __name__ == '__main__':
    app.run('localhost', port=8080, debug = False)