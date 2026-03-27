from flask import Flask, render_template, request
from controller import get_accounts_by_fecha_rut
from controller import get_num_cuentas_accounts_by_fecha 
from model import valida_conexion
import webbrowser 
from threading import Timer

app = Flask(__name__)
#7142444
@app.route("/", methods=["GET", "POST"])
def index():

    resultados = None
    fecha_evento = ""
    rut = "" 
    num_cuenta = ""
    


    estado_conexion = valida_conexion()


    if request.method == "POST":
        fecha_evento = request.form.get("fecha_evento", "").strip()
        rut_str = request.form.get("rut", "").strip() 
        num_cuenta_str = request.form.get("num_cuenta","").strip()
     
        if fecha_evento and rut_str.isdigit():
            rut = int(rut_str)
            resultados = get_accounts_by_fecha_rut(fecha_evento, rut)
        elif fecha_evento and num_cuenta_str.isdigit(): 
            num_cuenta = int(num_cuenta_str) 
            resultados = get_num_cuentas_accounts_by_fecha(fecha_evento,num_cuenta)
        else:
            resultados = []

    return render_template(
        "index.html",
        resultados=resultados,
        fecha_evento=fecha_evento,
        rut=rut,
        estado_conexion=estado_conexion
    )

def open_browser():
    webbrowser.open_new("http://127.0.0.1:5000")

if __name__ == "__main__":
    Timer(1, open_browser).start()
    app.run(debug=False)
