from flask import Flask,render_template,request
import requests

api_key = "3410cdd8df5e2b37cb7fbf20fc3f1dc6"

url = f"https://api.openweathermap.org/data/2.5/weather?q=London&appid={api_key}"
app = Flask(__name__)

@app.route("/",methods=["GET","POST"])
def index():
    clima = None
    erro = None
    if request.method == "POST":
        cidade = request.form.get("cidade")
        if cidade:
            url = f"https://api.openweathermap.org/data/2.5/weather?q={cidade}&appid={api_key}"
            try:
                res = requests.get(url)
                print(res.status_code)
                if res.status_code == 200:
                    clima = res.json()
                else:
                    erro = "cidade não encontrada!"
            except requests.exceptions.RequestException:
                erro = "Erro ao conectar com o servidor."
    return render_template("index.html",clima = clima,erro = erro)
    
if __name__ == "__main__":
    app.run(debug=True)