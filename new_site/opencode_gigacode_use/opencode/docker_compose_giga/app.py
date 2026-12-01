from flask import Flask, request, jsonify

app = Flask(__name__)

@app.route('/health')
def health():
    return "OK"

@app.route('/v1/chat/completions', methods=['POST'])
def completions():
    # Возвращаем формат, похожий на GigaChat, чтобы GigaCode не ругался
    return jsonify({
        "choices": [
            {
                "message": {
                    "content": "Mock response from GigaChat (test mode)"
                }
            }
        ]
    })

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=8080)
