from flask import Flask

app = Flask(__name__)

@app.route('/hello', methods=['GET'])
def hello():
    
    return '''
<html lang="pt-br">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Servidor Local Flask </title>
    <style>
        body {
            font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
            color: #333;
            background-color: #f4f4f9;
            text-align: center;
            padding: 50px;
        }
        h1 {
            color: #4CAF50; /* Verde vibrante */
            border-bottom: 2px solid #4CAF50;
            padding-bottom: 10px;
        }
        p {
            font-size: 1.1em;
            color: #555;
            margin-bottom: 25px;
        }
        ul {
            list-style-type: none;
            padding: 0;
            max-width: 400px;
            margin: 0 auto;
            text-align: left;
        }
        li {
            background-color: #ffffff;
            border: 1px solid #ddd;
            margin-bottom: 10px;
            padding: 10px;
            border-radius: 5px;
            box-shadow: 2px 2px 5px rgba(0, 0, 0, 0.1);
        }
    </style>
</head>
<body>
    <h1>API Flask criada com sucesso! </h1>
    
    <p>servidor local usando Flask em Python.</p>
    
    <h2>Elementos Extras Adicionados:</h2>
    <ul>
        <li>H1 e P com estilos melhores.</li>
        <li>Uma Lista Não Ordenada.</li>
        <li>estilos para as cores de fundo e sombra.</li>
    </ul>
    
</body>
</html>
'''


if __name__ == '__main__':
    
    app.run(debug=True, host='0.0.0.0', port=5000)