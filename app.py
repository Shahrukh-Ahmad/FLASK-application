### Flask App URL Routing

from flask import Flask, request, render_template, redirect, url_for,jsonify
# request library is used know this request is GET or POST
# render_template is used to render the HTML file, so that we can use HTML file in our application


# Create a Flask application Application

app = Flask(__name__)   # __main__ is a entry point for the application

@app.route("/",methods=['GET'])  # this is a decorator, in this decorator we have to give the URL, what would be be the first URL
## / means if i go to home page so bydefault it will go to this function,
## the second parameter is the Methods, in the Method we will use two methods GET and POST, bydefault it is GET method
def home():
    return "<h1>Welcome to the Home Page!</h1>"


@app.route("/index",methods=['GET'])  # this is another URL, if we go to /index then it will go to this function
def index():
    return "<h2>This is the Index Page!</h2>"

# Variable Rule
@app.route("/success/<int:score>")
def success(score):
    # return f"<h3>Congratulations! Your score is: {score}.</h3>"
    return "The person has passed and the score is:"+ str(score)


@app.route("/fail/<int:score>")
def fail(score):
     return "The person has failed and the score is:"+ str(score)

# GET : if we are searching anything so we are questing somgthing from the server so this is GET Request method
# POST : if we are sending something to the server, like form submission it's called POST Request method
@app.route("/form", methods=["GET", "POST"])
def form():
    if request.method == "GET":
        return render_template("form.html")
    else:
        maths = float(request.form["maths"])
        science = float(request.form["science"])
        english = float(request.form["english"])

        average_marks = (maths + science + english) / 3

        if average_marks >= 50:
            res = "success"
        else:
            res = "fail"

        return redirect(url_for(res, score=average_marks))



## create an API using Postman
@app.route("/api", methods=["POST"])
def calculate_sum():
    data = request.get_json()
    a_val=float(dict(data)['a'])
    b_val=float(dict(data)['b'])
    return jsonify({"sum": a_val + b_val})



if __name__== "__main__":
    app.run(debug=True)   ## here if i ma not giving URL so it will take local host
