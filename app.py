from flask import Flask

app = Flask(__name__)

@app.route("/")
def inicio():
    return """
    <!DOCTYPE html>
    <html lang="es">
    <head>
        <meta charset="UTF-8">
        <title>Mi laboratorio Flask</title>
    </head>
    <body>
        <h1>Servidor funcionando</h1>
        <p>Bienvenido.</p>
        <p>Aver el papoi jejeje.</p>
    </body>
    </html>
    """

if __name__ == "__main__":
    app.run()

