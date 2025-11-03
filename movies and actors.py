# Import the libraries to connect to the database and present the information in tables
import sqlite3
from tabulate import tabulate

# This is the filename of the database to be used
DB_NAME = 'movies and actors.db'

def print_query(view_name:str):
    ''' Prints the specified view from the database in a table '''
    # Set up the connection to the database
    db = sqlite3.connect(DB_NAME)
    cursor = db.cursor()
    # Get the results from the view
    sql = "SELECT * FROM '" + view_name + "'"
    cursor.execute(sql)
    results = cursor.fetchall()
    # Get the field names to use as headings
    field_names = "SELECT name from pragma_table_info('" + view_name + "') AS tblInfo"
    cursor.execute(field_names)
    headings = list(sum(cursor.fetchall(),()))
    # Print the results in a table with the headings
    print(tabulate(results,headings))
    db.close()

menu_choice =''
while menu_choice != 'Z':
    menu_choice = input('welcome to Movies with actors database\n\n'
                        'Type the letter for the information you want:\n'
                        'A: The movies from paramount pictures\n'
                        'B: Movies made by Vin Diesel\n'
                        'C: All of the information of the table\n'
                        'D: the time series on multiple occasions\n'
                        'E: Where are the movies available on\n'
                        'F: What year was the movie made in 2019\n'
                        'G: Which actors were screen acting in action movies\n'
                        'H: Which movies were Tom Holland in\n'
                        'I: What movies are on netflix\n'
                        'J: Which movies are action movies\n'
                        'K: How long is the movie and where was it filmed\n'
                        'Z: Exit\n\nType option here: ')
  menu_choice == menu_choice
    if menu_choice == 'A':
        print_query('Paramount Pictures')
    elif menu_choice == 'B':
        print_query('vin diesel')
    elif menu_choice == 'C':
        print_query('all info')
    elif menu_choice == 'D':
        print_query('Time series with multiple places')
    elif menu_choice == 'E':
        print_query('where the movies are available at')
    elif menu_choice == 'F':
        print_query('2019')
    elif menu_choice == 'G':
        print_query('321 action!!')
    elif menu_choice == 'H':
        print_query('tom holland')
    elif menu_choice == 'I':
        print_query('netflix and chill')
    elif menu_choice == 'J':
        print_query('action')
    elif menu_choice == 'K':
        print_query('what time is it')