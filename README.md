### SQL database creation and query commands

This project uses a data csv consisting of Premier League match stats for season 23-24 from football-data.co.uk to explore using sql queries on it.

Some columns in the initial data are not configured for sql column headers, and have been removed prior eg columns containing '>' characters

The file 'create_sql_db.py' constructs the initial sql db 'football_data.db'

The notebook 'sql_commands.ipynb' uses the sqlite3 library to create the cursor connection object from which sql queries can be run.

The notebook 'sql_tutorial.ipynb' is a cheatsheet for basic command structures.

A helper function to wrap the cursor methods and produce tabular outputs is used to simplify sql command scripts.

The result of SQL queries can be passed through a pandas.read_sql method to return a pandas df, for next stage processing/modelling/visuals/storage. 

Always make sure conn.close() is run after each sessions to avoid future 'database locked' errors.



