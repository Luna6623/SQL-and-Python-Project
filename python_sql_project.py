import mysql.connector

conn = mysql.connector.connect(host = "localhost", user = "sqluser",passwd = "password",database = "VA_DB")

cursor = conn.cursor()

def userInput():
    boolean = False
    while not(boolean):
        try:
            print("Type 1 to input a county or type 2 to input an independent city")
            ctyType = float(input())
            if (ctyType == 1):
                ctyInput()
            elif (ctyType == 2):
                indCityInput()
            else:
                boolean = True
        except ArithmeticError:
            print("Please enter either 1 or 2")

def ctyInput():   
    try:
        cty_name = input("Enter the county name: ")
        FIPS_code = input("Enter the FIPS code: ")
        cty_seat = input("Enter the county seat: ")
        est_year = float(input("Enter the year the county was established: "))
        origin = input("Enter the county's origin: ")
        population = float(input("Enter the county's population: "))
        area = float(input("Enter the county's area: "))

        sql = "INSERT INTO county (name, FIPS_code, seat, est_year, origin, pop, area) VALUES (%s, %s, %s, %s, %s, %s, %s)"
        vals = (cty_name, FIPS_code, cty_seat, est_year, origin, population, area)
        cursor.execute(sql, vals)

        conn.commit()

        cursor.execute("SELECT name FROM county")
        result = cursor.fetchone()

        print(result)
    except ArithmeticError:
        print("The county population and area must be whole numbers")

def indCityInput():   
    try:
        cty_name = input("Enter the city name: ")
        FIPS_code = input("Enter the FIPS code: ")
        cty_seat = input("Enter the city seat: ")
        est_year = float(input("Enter the year the city was established: "))
        origin = input("Enter the city's origin: ")
        population = float(input("Enter the city's population: "))
        area = float(input("Enter the city's area: "))

        sql = "INSERT INTO county (name, FIPS_code, seat, est_year, origin, pop, area) VALUES (%s, %s, %s, %s, %s, %s, %s)"
        vals = (cty_name, FIPS_code, cty_seat, est_year, origin, population, area)
        cursor.execute(sql, vals)

        conn.commit()

        cursor.execute("SELECT name FROM county")
        result = cursor.fetchone()

        print(result)
    except ArithmeticError:
        print("The county population and area must be whole numbers")

def selectAll():
    selectionBoolean = False
    printstatment = ""
    while not(selectionBoolean):
        try:
            print("Enter the document you want \n1. Counties \n2. Towns \n3. Go back to main menu")
            selectInput = float(input())
            if (selectInput == 1):
                cursor.execute("SELECT * FROM county")
                printstatment = cursor.fetchone()
            elif (selectInput == 2):
                cursor.execute("SELECT * FROM town")
                printstatment = cursor.fetchone()
            else:
                selectionBoolean = True
            
            print(" \n")
            for i in printstatment:
                print(i, end = "")
                print(",", end=" ")
            print(" \n")
        except ArithmeticError:
            print("Please enter a number")


mainBoolean = False
while not(mainBoolean):
    mainInput = float(input("Enter the number of the area that you want to go to \n1. Enter information \n2. Select Entire Table \n10. Exit program\n"))
    if (mainInput == 1):
        userInput()
    elif (mainInput == 2):
        selectAll()
    elif (mainInput == 10):
        mainBoolean = True
    else:
        print("Please enter one of the numbers above")


