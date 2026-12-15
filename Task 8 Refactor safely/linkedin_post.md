This week I completed a safe refactoring exercise on a 150-line Python order-processing script that originally mixed CSV parsing, input validation, discount rules, tax math, printing, and report formatting inside one giant function.

Before changing any code, I wrote 12 pytest characterization tests to lock in the existing outputs, error messages, and edge cases like empty input, malformed rows, and negative quantities. Then I refactored the file in small steps: extracting constants, parse_line, validate_order, discount and tax helpers, and report formatting, running pytest before every commit without editing a single test.

The main lesson for me was how easily an unverified refactor can subtly reorder validation checks or change edge-case behaviour, and why tests must come first.

#SoftwareEngineering #Python #CleanCode
