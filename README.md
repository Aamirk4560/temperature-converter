# 🌡️ Temperature Converter

A small Streamlit app that converts temperatures between Celsius, Fahrenheit and Kelvin as you type.

## Features

- Convert from any of the three units to the other two at once
- Rejects temperatures below absolute zero

## How it works

Every value is converted to Celsius first and then to the target unit, so each unit needs only two formulas.

## Getting started

You need Python 3.11 or newer.

```bash
git clone https://github.com/Aamirk4560/temperature-converter.git
cd temperature-converter
python -m venv .venv
source .venv/bin/activate   # Windows: .venv\Scripts\activate
pip install -r requirements.txt
streamlit run app.py
```

The app opens at http://localhost:8501.

## Project structure

| File | Purpose |
|---|---|
| `app.py` | Streamlit interface |
| `converter.py` | Conversion functions |
| `test_converter.py` | Tests |

## Tests

```bash
pip install pytest
python -m pytest
```

## Author

Aamir Ali ([@Aamirk4560](https://github.com/Aamirk4560))
