from flask import Flask, render_template, request
import random

app = Flask(__name__)

# =====================================================
# RANDOM PREDVIĐANJA
# =====================================================

future_predictions = [
    "Za 3 godine pronaći ćeš novčanicu od 50€ u staroj jakni.",
    "Tvoj frižider krije tajnu koja će promeniti tvoj život.",
    "Jednog dana ćeš slučajno postati poznat na internetu.",
    "Vrlo uskoro ćeš pojesti najbolju picu svog života.",
    "Tvoja budućnost krije misterioznu osobu sa slovom M.",
    "U narednih 6 meseci čeka te neočekivani dobitak.",
    "Sudbina kaže da ćeš jednog dana imati ogroman uspeh.",
    "Jedna poruka koju uskoro dobiješ promeniće ti planove.",
    "Tvoja sreća raste svakog petka posle 21h.",
    "U budućnosti ćeš imati mnogo para, ali ćeš ih trošiti na gluposti.",
    "Kosmička energija kaže da te čeka veliko putovanje.",
    "Uskoro ćeš upoznati osobu koja obožava burek isto kao ti.",
    "Tvoja aura pokazuje talenat za bogatstvo.",
    "Sudbina kaže da nikad nećeš naći drugu čarapu iz para.",
    "U budućnosti ćeš imati luksuzan auto... makar kao wallpaper.",
    "Tvoje ime će jednog dana neko vikati na stadionu.",
    "Čeka te sreća u ljubavi i još veća sreća u hrani.",
    "Tvoj telefon će uskoro pasti, ali ekran će preživeti.",
    "Jednog dana ćeš slučajno poslati pogrešnu poruku pogrešnoj osobi.",
    "Sudbina kaže da ćeš uskoro dobiti odličnu ideju za zaradu.",
    "U narednom periodu čeka te puno smeha.",
    "Tvoja budućnost je svetla kao ring light influensera.",
    "Jednog dana ćeš se probuditi i odmah opet zaspati.",
    "Vrlo uskoro ćeš čuti pesmu koja će ti ući u glavu zauvek.",
    "Kosmos vidi veliki uspeh ako ne zaboraviš lozinku od emaila.",
    "Tvoj pas ili mačka znaju nešto što ti ne znaš.",
    "U budućnosti te čeka mnogo sreće i malo WiFi problema.",
    "Jednog dana ćeš napraviti nešto viralno.",
    "Sudbina ti poručuje: ne jedi sumnjiv burek posle ponoći.",
    "Velika energija bogatstva dolazi prema tebi."
]

# =====================================================
# HOME
# =====================================================

@app.route("/", methods=["GET", "POST"])
def home():
    prediction = None

    if request.method == "POST":
        ime = request.form.get("ime")
        prezime = request.form.get("prezime")
        datum = request.form.get("datum")

        prediction = random.choice(future_predictions)

    return render_template("index.html", prediction=prediction)


# =====================================================
# ABOUT
# =====================================================

@app.route("/about")
def about():
    return render_template("about.html")


# =====================================================
# RUN
# =====================================================

if __name__ == "__main__":
    app.run(debug=True)