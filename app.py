from flask import Flask, request
from redis import Redis

app = Flask(__name__)
db = Redis(host="redis", port=6379, decode_responses=True)



guide = {
        "Cough": "Rest and drink fluids. See a health worker if it lasts over 2 weeks or there is blood.",
        "Cold": "Rest and drink fluids. Antibiotics do not cure a cold.",
        "Catarrh": "Salt water nose drops may help. See a health worker if it lasts over 10 days.",
        "Headache": "Rest and drink water. Paracetamol may help. Follow the pack.",
        "Fever": "Get a malaria test and see a health worker. Drink fluids. Paracetamol may help. Follow the pack.",
        "Malaria": "Get a test. A pharmacist or doctor should choose the medicine. Finish the full course.",
        "Typhoid": "See a doctor for a test and treatment. Do not take antibiotics on your own.",
        }

style = """
<style>
  body { font-family: Arial, sans-serif; background: #e8f5f1; color: #16352d; padding: 16px; }
  .card {background: white; max-width: 500px; margin: auto; padding: 24px; border-radius: 16px; box-shadow: 0 4px 14px #0002; }
  h1, h3 { color: #0f766e; }
  label { display: block; padding: 10px; margin: 6px 0; border: 1px solid #cde5df; border-radius: 8px; }
  button { width: 100%; padding: 12px; margin-top: 8px; background: #0f766e; color: white; border: 0; border-radius: 8px; font-size: 16px; }
  .warning { background: #fdecea; border-left: 5px solid #c62828; padding: 4px 12px; margin-top: 16px; }
</style>
"""


@app.route("/", methods=["GET", "POST"])
def home():
    result = ""
    picked = []
    for name in request.form.getlist("sickness"):
        if name in guide:
            result += f"<h3>{name}</h3><p>{guide[name]}</p>"
            picked.append(name)

    if picked:
        db.lpush("searches", " + ".join(picked))

    boxes = ""
    for name in guide:
        boxes += f'<label><input type="checkbox" name="sickness" value="{name}"> {name}</label>'

    history = ""
    for item in db.lrange("searches", 0, 4):
        history += f"<li>{item}</li>"

    return f"""
    <meta name="viewport" content="width=device-width, initial-scale=1">
    {style}
    <div class="card">
      <h1>Health Guide</h1>
      <p>General information, not a prescription.</p>
      <form method="post">{boxes}<button> Show advice</button></form>
      {result}
      <div class="warning">
        <p>General information, not a prescription.</p>
        <p>For a child, pregnancy, older age, other illness or other medicines, ask a health worker first.</p>
        <p>Do not take two medicines that both contain paracetamol.</p>
      <div/>
      <h3>Recent searches</h3>
        <ul>{history}</ul>
    </div>
    """

app.run(host="0.0.0.0", port=5000)
