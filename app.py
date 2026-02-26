from flask import Flask, request, session, redirect, url_for
import os

# Correct app initialization
app = Flask(__name__)

# Weak secret key (intentionally insecure)
app.secret_key = "12345"

# Insecure cookie settings (for CSRF testing)
app.config.update(
    SESSION_COOKIE_HTTPONLY=False,
    SESSION_COOKIE_SECURE=False,
    SESSION_COOKIE_SAMESITE=None
)

users = {"admin": "admin"}
balance = 10000


# Login Page
@app.route("/", methods=["GET", "POST"])
def login():

    if request.method == "POST":

        username = request.form.get("username")
        password = request.form.get("password")

        if username in users and users[username] == password:
            session["user"] = username
            return redirect(url_for("dashboard"))

        return "Invalid Login"

    return """
    <h2>Login Page</h2>

    <form method="POST">

    Username:
    <input name="username"><br><br>

    Password:
    <input type="password" name="password"><br><br>

    <input type="submit" value="Login">

    </form>
    """


# Dashboard
@app.route("/dashboard")
def dashboard():

    if "user" not in session:
        return redirect(url_for("login"))

    return f"""
    <h2>Dashboard</h2>

    Logged in as: {session['user']}

    <br><br>

    Balance: {balance}

    <br><br>

    <a href="/transfer?amount=1000">
    Transfer 1000 (GET METHOD)
    </a>

    <br><br>

    <a href="/logout">
    Logout
    </a>
    """


# Fully Vulnerable Transfer
@app.route("/transfer", methods=["GET", "POST"])
def transfer():

    global balance

    if "user" not in session:
        return redirect(url_for("login"))

    amount = request.values.get("amount")

    if amount:
        try:
            amount = int(amount)
            balance -= amount

            return f"""
            <h3>Transfer Completed</h3>

            New Balance: {balance}

            <br><br>

            <a href="/dashboard">Back</a>
            """

        except:
            return "Invalid Amount"

    return """
    <h2>Transfer Money</h2>

    <form method="POST">

    Amount:
    <input name="amount">

    <input type="submit" value="Transfer">

    </form>
    """


# Logout (also vulnerable)
@app.route("/logout")
def logout():

    session.clear()

    return redirect(url_for("login"))


# Correct main function
if __name__ == "__main__":

    port = int(os.environ.get("PORT", 5000))

    app.run(host="0.0.0.0", port=port)