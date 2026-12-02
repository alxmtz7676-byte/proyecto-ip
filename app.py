
from flask import Flask, render_template_string
from datetime import datetime

app = Flask(__name__)

HTML = """
<!DOCTYPE html>
<html lang="es">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Mi laboratorio Flask</title>

    <style>
        body {
            margin: 0;
            font-family: Arial, sans-serif;
            background: #101827;
            color: white;
            display: flex;
            justify-content: center;
            align-items: center;
            min-height: 100vh;
        }

        .container {
            background: #1e293b;
            padding: 40px;
            border-radius: 16px;
            max-width: 550px;
            text-align: center;
            box-shadow: 0 10px 30px #0005;
        }

        h1 {
            color: #38bdf8;
        }

        p {
            color: #cbd5e1;
            line-height: 1.6;
        }

        .status {
            color: #4ade80;
            font-weight: bold;
        }

        footer {
            margin-top: 25px;
            font-size: 12px;
            color: #94a3b8;
        }
    </style>
</head>

<body>
    <div class="container">
        <h1>Mi laboratorio Flask</h1>

        <p class="status">● Servidor funcionando</p>

        <p>
            Bienvenido a mi servidor web.
        </p>

        <p>
            Aver el papoi jeje.
        </p>

        <p>
            Hora del servidor: {{ hora }}
        </p>

        <footer>
            Ubicacion: San Anteonio Texas.
        </footer>
    </div>
</body>
</html>
"""

@app.route("/")
def inicio():
    hora = datetime.now().strftime("%d/%m/%Y %H:%M:%S")
    return render_template_string(HTML, hora=hora)

if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000, debug=False)


