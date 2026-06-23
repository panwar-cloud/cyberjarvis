from flask import Flask, render_template

app = Flask(__name__)


@app.route("/")
def home():

    incidents = []

    high_count = 0
    medium_count = 0

    try:

        with open("alerts/incidents.txt", "r") as file:

            content = file.read()

            entries = content.split("----------------------------------------")

            for entry in reversed(entries):

                entry = entry.strip()

                if not entry:
                    continue

                incidents.append(entry)

                if "[HIGH]" in entry:
                    high_count += 1

                elif "[MEDIUM]" in entry:
                    medium_count += 1

    except:

        pass

    return render_template(
        "index.html",
        incidents=incidents[:20],
        high_count=high_count,
        medium_count=medium_count
    )


if __name__ == "__main__":
    app.run(debug=True)