from flask import Flask,render_template 

app=Flask (__name__)

@app.route("/")
def inicio():
    return render_template("index.html")
@app.route("/base")
def base():
    return render_template("base.html")
@app.route("/nosotros")
def nosotros():
     return render_template("nosotros.html")
@app.route("/servicio")
def servicios():
     return render_template("servicio.html")
@app.route("/contacto")
def contacto():
     return render_template("contacto.html")

@app.route("/donacion")
def donacion():
     return render_template("donacion.html")
if __name__ == "__main__":
     app.run()

