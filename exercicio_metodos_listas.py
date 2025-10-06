from flask import Flask, request

app = Flask(__name__)

@app.route("/telemetria", methods=["POST"])
def receber_dados():
    data = request.get_json(force=True)  # força interpretar como JSON
    with open("telemetria.log", "a") as f:
        f.write(str(data) + "\n")
    return {"status": "ok"}, 200

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)  # escuta em todas as interfaces