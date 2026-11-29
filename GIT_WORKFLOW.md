# Пример Git workflow для лабораторной работы

Ниже приведён рекомендуемый порядок работы с ветками. Используйте его как инструкцию для самостоятельного повторения локально.

```bash
git checkout -b feature/refactoring
git add src/
git commit -m "refactor: split weather logic into package modules"

git checkout -b feature/cli
git add main.py src/weathercli/cli.py
git commit -m "feat: add argparse command line interface"

git checkout main
git merge feature/refactoring
git merge feature/cli
git log --graph --oneline --all
```

Публикация репозитория:

```bash
git remote add origin https://github.com/glukozaalina1-cloud/lab-10-weather-cli.git
git push -u origin main
```

Не создавайте фиктивные коммиты: фиксируйте реальные законченные изменения.
