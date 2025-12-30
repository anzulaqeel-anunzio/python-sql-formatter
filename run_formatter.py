# Developed for Anunzio International by Anzul Aqeel. Contact +971545822608 or +971585515742. Linkedin Profile: linkedin.com/in/anzulaqeel

import argparse
import sys
import os
from formatter.core import format_sql

def main():
    parser = argparse.ArgumentParser(description="Format SQL queries.")
    parser.add_argument("query", nargs="?", help="SQL string to format")
    parser.add_argument("--file", help="Path to SQL file")
    
    args = parser.parse_args()

    sql_content = ""

    if args.file:
        if not os.path.exists(args.file):
            print(f"Error: File '{args.file}' not found.")
            sys.exit(1)
        with open(args.file, "r") as f:
            sql_content = f.read()
    elif args.query:
        sql_content = args.query
    else:
        print("Usage: python run_formatter.py 'SELECT...' OR python run_formatter.py --file query.sql")
        sys.exit(1)

    formatted_sql = format_sql(sql_content)
    print("\n--- Formatted SQL ---\n")
    print(formatted_sql)
    print("\n---------------------\n")

if __name__ == "__main__":
    main()

# Developed for Anunzio International by Anzul Aqeel. Contact +971545822608 or +971585515742. Linkedin Profile: linkedin.com/in/anzulaqeel
