# weather-cli

Консольная утилита для чтения, фильтрации и анализа числовых показаний метеостанции. Проект переносит фабрики-замыкания, декораторы, класс `WeatherReport` и `WeatherPipeline` из лабораторной работы №8 в модульный пакет и CLI.

## Вариант и входные данные

Лабораторная работа №8, вариант **Closure_4**. Входной формат — `.txt`: список чисел `list[float]`, по одному значению на строку.

## Установка

- Python 3.10 или новее.
- Внешние библиотеки не требуются.

```bash
git clone https://github.com/glukozaalina1-cloud/lab-10-weather-cli.git
cd lab-10-weather-cli
python main.py --help
```

## Примеры запуска

```bash
python main.py -i data/input.txt -m process --min-mm 1008 -o data/output.txt
python main.py -i data/input.txt -m process --reference 1000 -v
python main.py -i data/input.txt -m analyze --reference 1000
python main.py -i data/input.txt -m stats
python -m unittest discover tests -v
```

## Режимы

- `process` — собирает `WeatherPipeline` из фабрик ЛР8, применяет преобразователи и сохраняет результат.
- `analyze` — применяет преобразователи через `WeatherReport`, выводит размер и историю, сохраняет результат.
- `stats` — выводит количество значений, минимум, максимум, среднее и число уникальных значений.

## Тестирование

```bash
python -m unittest discover tests -v
```

## Автор

- Автор: **Зиганшина Алина Руслановна**
- Группа: **ИТ-3**
- GitHub: https://github.com/glukozaalina1-cloud/lab-10-weather-cli
