ERROR_SIGNATURES = [
    "you have an error in your sql syntax",
    "warning: mysql",
    "mysql_fetch",
    "pdoexception",
    "odbc",
    "unclosed quotation mark",
    "quoted string properly terminated",
    "ora-01756",
]

def is_sql_error(response_text: str) -> bool:
    lower_response = response_text.lower()

    for error in ERROR_SIGNATURES:
        if error in lower_response:
            return True

            return Falsest