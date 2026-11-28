# Calculator

A calculator in two flavours: a web app and a terminal app.

## Web app

`index.html` is a self-contained calculator page with a dark theme. Open it in a browser, or use the GitHub Pages version (deployed by `.github/workflows/static.yml`).

## Terminal app

```sh
python3 calculator.py
```

Two modes:

- **Step by step:** enter a number, an operator (`+ - * / // % **` or `^`) and a second number.
- **Expression:** type a whole expression such as `(2 + 3) ** 2 / 5`.

Expressions are evaluated with a small AST walker that only allows arithmetic operators, so `eval()` is never called on user input.
