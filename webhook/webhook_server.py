from flask import Flask, request
import os

app = Flask(__name__)

@app.route('/webhook', methods=['POST'])
def webhook():
    data = request.json
    if data and data.get('alerts'):
        os.system("ansible-playbook ansible/playbook.yml")
        return "Ansible playbook executed", 200
    return "No action taken", 200

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5001)
