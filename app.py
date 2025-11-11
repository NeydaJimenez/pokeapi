from flask import Flask, render_template, request
import requests
import random

app = Flask(__name__)

@app.route('/', methods=['GET', 'POST'])
def index():
    if request.method == 'POST':
        if 'buscar' in request.form:
            pokemon_name = request.form['pokemon'].strip().lower()
        elif 'aleatorio' in request.form:
            pokemon_name = str(random.randint(1, 898))
        else:
            pokemon_name = None

        if pokemon_name:
            url = f'https://pokeapi.co/api/v2/pokemon/{pokemon_name}'
            response = requests.get(url)

            if response.status_code == 200:
                data = response.json()
                pokemon_data = {
                    'name': data['name'].capitalize(),
                    'id': data['id'],
                    'image': data['sprites']['front_default'],
                    'types': [t['type']['name'] for t in data['types']],
                    'height': data['height'] / 10,
                    'weight': data['weight'] / 10
                }
                return render_template('resultados.html', pokemon=pokemon_data)
            else:
                error = f"No se encontró el Pokémon '{pokemon_name}'."
                return render_template('index.html', error=error)

    return render_template('index.html')


if __name__ == '__main__':
    app.run(debug=True)