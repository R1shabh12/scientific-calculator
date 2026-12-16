# Scientific Calculator

A command-line calculator for arithmetic, powers, trigonometry and logarithms. It parses an expression into a syntax tree and evaluates supported operators and functions rather than running it as Python code.

## Run it

Requires Python 3.8 or newer. No packages to install.

```sh
python main.py
```

```text
> sqrt(81)+2^3
17.0
> log(1000)
3.0
> history
sqrt(81)+2^3 = 17.0
log(1000) = 3.0
```

Angles are in degrees. `log` is base 10, `ln` is natural log, and `pi` and `e` are available as constants. Type `quit` to close it. History lasts only as long as the current session.

## Tests

```sh
python -m unittest discover -s tests -v
```
