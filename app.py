from flask import Flask, render_template, request, redirect, url_for, flash
import requests

app = Flask(__name__)
app.secret_key = 'tu_clave_secreta_aqui'  
API = "https://api.spoonacular.com/recipes/complexSearch"

@app.route("/")
def index():
    return render_template('index.html')  

@app.route('/search', methods=['POST'])
def search_nutriapi():
    nutri_name = request.form.get('nutri_name', '').strip().lower()
    
    if not nutri_name:
        flash('Por favor, ingresa un nombre de una comida', 'Error')
        return redirect(url_for('index'))

    try:
      
        api_key = 'YOUR_API_KEY'
        resp = requests.get(f"{API}?query={nutri_name}&apiKey={api_key}")
        
        if resp.status_code == 200:
            nutri_data = resp.json()
            if nutri_data['results']:
                receta = nutri_data['results'][0]  a
                return render_template('comida.html', receta=receta)  
            else:
                flash('No se encontraron resultados para esa comida.', 'Error')
                return redirect(url_for('index'))  
        else:
            flash('Error al obtener datos de la API', 'Error')
            return redirect(url_for('index'))  
    except Exception as e:
        flash(f'Error en la conexión: {str(e)}', 'Error')
        return redirect(url_for('index'))  

if __name__ == '__main__':
    app.run(debug=True)  















