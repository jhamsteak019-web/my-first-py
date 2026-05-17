from flask import Flask, request, render_template_string
from datetime import datetime

app = Flask(__name__)

visitors = []

PAGE = """
<!DOCTYPE html>
<html>
<head>
    <title>Device Checker</title>
</head>
<body>
    <h2>Welcome</h2>

    <script>
        fetch("/collect", {
            method: "POST",
            headers: {"Content-Type": "application/json"},
            body: JSON.stringify({
                userAgent: navigator.userAgent,
                platform: navigator.platform,
                language: navigator.language,
                screen: screen.width + "x" + screen.height,
                timezone: Intl.DateTimeFormat().resolvedOptions().timeZone
            })
        });
    </script>

</body>
</html>
"""

@app.route("/")
def home():
    return render_template_string(PAGE)

@app.route("/collect", methods=["POST"])
def collect():
    data = request.json
    data["ip"] = request.remote_addr
    data["time"] = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    visitors.append(data)

    print(data)

    return {"status": "saved"}

@app.route("/admin")
def admin():
    html = "<h2>Visitor Logs</h2>"

    for v in visitors:
        html += f"""
        <hr>
        <p><b>Time:</b> {v.get('time')}</p>
        <p><b>IP:</b> {v.get('ip')}</p>
        <p><b>Device:</b> {v.get('userAgent')}</p>
        <p><b>Platform:</b> {v.get('platform')}</p>
        <p><b>Screen:</b> {v.get('screen')}</p>
        <p><b>Language:</b> {v.get('language')}</p>
        """

    return html

if __name__ == "__main__":
    app.run(debug=True)