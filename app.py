from flask import Flask, render_template, request, redirect, url_for, flash, session
app = Flask(__name__)

@app.route ("/")
def inicio ():
    
    @app.route ("/clasificar_macro",  methods=("GET,POST"))
    def clasificador ():
        if request.method == 'POST':
            grasas = request.form["grasas"]
            proteinas = request.form["proteinas"]
            carbohidratos = request.form["carbohidratos"]
        
        
    return("formulario.html")
if __name__ == "__main__":
    app.run(debug=True)


