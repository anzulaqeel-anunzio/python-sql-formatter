# Developed for Anunzio International by Anzul Aqeel. Contact +971545822608 or +971585515742. Linkedin Profile: linkedin.com/in/anzulaqeel

import sqlparse

def format_sql(sql_content):
    """
    Formats the given SQL content using sqlparse.
    """
    formatted = sqlparse.format(
        sql_content,
        reindent=True,
        keyword_case='upper',
        identifier_case='lower',
        strip_comments=False
    )
    return formatted

# Developed for Anunzio International by Anzul Aqeel. Contact +971545822608 or +971585515742. Linkedin Profile: linkedin.com/in/anzulaqeel
