 # Import the Flask class from the flask package
import requests
from flask import Flask, render_template, request, abort, redirect
from dogs import DOGS, BREEDS
from filters import filter_by_breed

# Create the web app
app = Flask(__name__)

# When someone visits the home page ("/"), run this function
@app.route("/")
def welcome():
    # Build welcome.html and tell the header that "home" is the active page
    return render_template("welcome.html", active_page="home")

# When someone visits /dogs, show the adoptable dogs page
@app.route("/dogs")
def dogs():
    # Read the chosen breed from the URL, for example /dogs?breed=Beagle
    # If there is no breed in the URL, use an empty string (All breeds)
    selected_breed = request.args.get("breed", "")

    # Keep only the dogs that match the chosen breed
    shown_dogs = filter_by_breed(DOGS, selected_breed)

    return render_template(
        "dogs.html",
        active_page="dogs",
        dogs=shown_dogs,
        breeds=BREEDS,
        selected_breed=selected_breed,
    )

# Find one dog in the list by its id. Returns None if no dog has that id.
def find_dog(dog_id):
    for dog in DOGS:
        if dog["id"] == dog_id:
            return dog
    return None


# A dog's profile page, for example /dogs/bella
@app.route("/dogs/<dog_id>")
def dog_profile(dog_id):
    dog = find_dog(dog_id)

    # If no dog has this id, show a "Not Found" page
    if dog is None:
        abort(404)

    # Keep the breed filter so "Back to all dogs" returns to the same list
    selected_breed = request.args.get("breed", "")

    return render_template(
        "dog_profile.html",
        active_page="dogs",
        dog=dog,
        selected_breed=selected_breed,
    )

# Where the microservices are running
VALIDATION_URL = "http://127.0.0.1:5102/validate"
RECORDS_URL = "http://127.0.0.1:5101/records"

# Fields the adopter or foster must fill in on the request form
REQUIRED_FORM_FIELDS = ["name", "email", "phone"]


# The request form for a dog, for example /dogs/bella/request?type=adopt
# GET shows the empty form. POST runs when the form is submitted.
@app.route("/dogs/<dog_id>/request", methods=["GET", "POST"])
def request_form(dog_id):
    dog = find_dog(dog_id)
    if dog is None:
        abort(404)

    # The request type must be "adopt" or "foster"
    request_type = request.args.get("type", "")
    if request_type != "adopt" and request_type != "foster":
        abort(404)

    # Showing the form for the first time: empty fields, no errors
    if request.method == "GET":
        empty_form = {"name": "", "email": "", "phone": "", "message": ""}
        return render_template(
            "request_form.html",
            active_page="dogs",
            dog=dog,
            request_type=request_type,
            form=empty_form,
            errors={},
        )

    # The form was submitted: collect what the user typed
    form = {
        "name": request.form.get("name", "").strip(),
        "email": request.form.get("email", "").strip(),
        "phone": request.form.get("phone", "").strip(),
        "message": request.form.get("message", "").strip(),
    }

    # Step 1: send the form to the Form Input Validation microservice
    validation_request = {"form": form, "required_fields": REQUIRED_FORM_FIELDS}
    validation_response = requests.post(VALIDATION_URL, json=validation_request)
    validation_result = validation_response.json()

    # If the form is invalid, show it again with the error messages
    if validation_result["status"] == "invalid":
        errors = {}
        for error in validation_result["errors"]:
            errors[error["field"]] = error["message"]
        return render_template(
            "request_form.html",
            active_page="dogs",
            dog=dog,
            request_type=request_type,
            form=form,
            errors=errors,
        )

    # Step 2: send the request to the Record Storage microservice to save it
    new_record = {
        "name": form["name"],
        "email": form["email"],
        "phone": form["phone"],
        "message": form["message"],
        "dog_name": dog["name"],
        "dog_id": dog["id"],
        "request_type": request_type,
    }
    save_response = requests.post(RECORDS_URL, json=new_record)
    save_result = save_response.json()
    record_id = save_result["id"]

    # Step 3: go to the confirmation page for the saved record
    return redirect("/requests/" + record_id)


# Confirmation page, for example /requests/REQ-0001
@app.route("/requests/<record_id>")
def request_confirmation(record_id):
    # Ask the Record Storage microservice for the saved record
    lookup_response = requests.get(RECORDS_URL + "/" + record_id)
    lookup_result = lookup_response.json()

    if lookup_result["status"] != "found":
        abort(404)

    return render_template(
        "request_confirmation.html",
        active_page="dogs",
        record_id=record_id,
        record=lookup_result["record"],
    )

# Start the server only when this file is run directly
if __name__ == "__main__":
    app.run(debug=True, port=5001)