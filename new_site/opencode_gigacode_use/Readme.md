НА НОУТЕ.

1. Сначала запустить Docker

из папки
/home/vasi/.config/opencode/docker_compose_giga
Запустить:
~/.config/opencode/docker_compose_giga/run.sh

cat run.sh:

```text
export ALLOW_SHELL=1
docker compose up -d
```

Ключ доступа к GigaCode лежит в файле .env:

````text
GIGACHAT_API_KEY=КЛЮЧ
PORT=8080
FEATURE_AUTO_APPROVAL=true
AUTO_APPROVE_ENABLED=1
ALLOW_AUTO_APPROVE=true
ALLOW_SHELL=1
````

Проверка после запуска:
curl -X POST http://localhost:8081/v1/chat/completions \
-H "Content-Type: application/json" \
-d '{"model": "GigaChat", "messages": [{"role": "user", "content": "привет"}]}'

Ответ:
{"choices":[{"message":{"content":"Mock response from GigaChat (test mode)"}}]}

=======================================

2. ЗАПУСК ОБОЛОЧКИ из каталога с проектом:
GigaCode это типа OpenCode. Перейти в каталог с проектом и запустить:

~/prog/java/companies@ /home/vasi/.local/opt/gigacode-cli/26.11.141/bin/gigacode --prompt-interactive

![gigacode_cli.png](gigacode_cli.png)

GigaCode CLI - это [https://gitverse.ru/docs/ai/ai-assistant-gigacode/getting-started-with-gigacode/quick-start](https://gitverse.ru/docs/ai/ai-assistant-gigacode/getting-started-with-gigacode/quick-start),
[https://neuraldeep.ru/gigacode-cli](https://neuraldeep.ru/gigacode-cli),
[Российский ответ Claude и ChatGPT: что такое GigaCode CLI от Сбера и кому он нужен](https://dzen.ru/a/apaLic1e8Veh1Nze) и т.п.

````shell
docker ps
````

````text
d87607d28811   gigachat:dev                                            "python3 /app/app.py"    2 days ago    Up 4 hours (unhealthy)   0.0.0.0:8081->8080/tcp, [::]:8081->8080/tcp                                                gigachat
````
