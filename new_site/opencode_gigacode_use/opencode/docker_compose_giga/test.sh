curl -X POST http://localhost:8081/v1/chat/completions \
  -H "Content-Type: application/json" \
  -d '{"model": "GigaChat", "messages": [{"role": "user", "content": "привет"}]}'
