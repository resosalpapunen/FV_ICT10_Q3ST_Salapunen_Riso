from pyscript import document, display

def log_ins(event):
    event.preventDefault()  # Prevent form submission

    username = document.getElementById("Email").value
    password = document.getElementById("Pass").value
    output = document.getElementById("output")

    def validate_username(name):
        if len(name) <= 7:
            return f"Username needs {7 - len(name)} more character(s)."
        return None

    def validate_password(pw):
        if len(pw) < 10:
            return f"Password needs {10 - len(pw)} more character(s)."
        if not any(c.isalpha() for c in pw):
            return "Password needs at least 1 letter."
        if not any(c.isdigit() for c in pw):
            return "Password needs at least 1 number."
        return None

    # Collect validation messages
    messages = list(filter(None, [
        validate_username(username),
        validate_password(password)
    ]))

    # Display results
    output.style.display = "block"
    if messages:
        output.innerHTML = "<br>".join(messages)
        output.style.color = "#7D1414"
    else:
        output.innerHTML = "Account created successfully!"
        output.style.color = "#000000"
