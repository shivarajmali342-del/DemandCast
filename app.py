from flask import Flask, render_template, request
import numpy as np
import pandas as pd

app = Flask(__name__)
rng = np.random.default_rng(21)
days = pd.date_range(end=pd.Timestamp.today().normalize(), periods=90, freq="D")
sales = np.maximum(0, 55 + 0.18*np.arange(90) + 12*np.sin(np.arange(90)*2*np.pi/7) + rng.normal(0, 5, 90))
history = pd.DataFrame({"date": days, "sales": sales})

@app.route("/", methods=["GET", "POST"])
def home():
    horizon = 7
    forecast = None
    if request.method == "POST":
        try:
            horizon = int(request.form.get("horizon", 7))
            if not 1 <= horizon <= 30:
                raise ValueError()
            window = history["sales"].tail(14).mean()
            forecast = [{"day": i+1, "demand": round(float(window), 1)} for i in range(horizon)]
        except ValueError:
            forecast = []
    recent = [{"date": r.date.strftime("%d %b"), "sales": round(float(r.sales),1)} for r in history.tail(7).itertuples()]
    return render_template("index.html", title="DemandCast", recent=recent, forecast=forecast, horizon=horizon)

if __name__ == "__main__":
    app.run(debug=True)
