# SQL Query Formatter (Python)

A wrapper around `sqlparse` to format and beautify SQL queries via CLI.

## Features

-   **Beautify SQL**: Reindent and capitalize keywords.
-   **File Input**: Read SQL from a file.
-   **Validation**: Basic syntax check (via parsing).

## Installation

1.  **Clone the repository**
2.  **Install Dependencies**
    ```bash
    pip install -r requirements.txt
    ```

## Usage

```bash
# Format a string
python run_formatter.py "SELECT * FROM users WHERE id > 100"

# Format a file
python run_formatter.py --file query.sql
```

## Contact

Developed for Anunzio International by Anzul Aqeel.
Contact +971545822608 or +971585515742.

## License

MIT


---
### 🔗 Part of the "Ultimate Utility Toolkit"
This tool is part of the **[Anunzio International Utility Toolkit](https://github.com/anzulaqeel-anunzio/ultimate-utility-toolkit)**.
Check out the full collection of **180+ developer tools, scripts, and templates** in the master repository.

Developed for Anunzio International by Anzul Aqeel.
