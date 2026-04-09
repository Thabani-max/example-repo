"""
This module contains the Shoe class and functions to manage shoe inventory.
The Shoe class represents a shoe with attributes such as country, code,
product, cost, and quantity. The module also includes functions to read shoe
data from a file, capture new shoe data, view all shoes, restock shoes,
search for a shoe, calculate value per item, and identify the shoe with
the highest quantity.
 """


class Shoe:

    def __init__(self, country, code, product, cost, quantity):
        """
        This function initialises the following attributes:
        - country
        - code
        - product
        - cost
        - quantity
        """

        self.country = country
        self.code = code
        self.product = product
        self.cost = cost
        self.quantity = quantity

    def get_cost(self):

        '''
        This method returns the cost of the shoe.
        '''
        return self.cost

    def get_quantity(self):

        '''
        This method returns the quantity of the shoes.
        '''
        return self.quantity

    def __str__(self):

        '''
        This method returns a string representation of a class object.
        '''
        return f"{self.country},{self.code},{self.product}," \
               f"{self.cost}, {self.quantity}"

# ==========Shoe list===========


# The list will be used to store a list of objects of shoes.
shoe_list = []

# ==========Functions outside the class==============


def read_shoes_data():

    '''
    This function will open the file inventory.txt
    and read the data from this file, then create a shoes object with this data
    and append this object into the shoes list. One line in this file
    represents data to create one object of shoes.
    '''

    try:
        with open("inventory.txt", "r") as file:

            for lines in file:
                temp_list = lines.strip()
                temp_list = temp_list.split(",")

                shoe_list.append(
                    Shoe(
                        temp_list[0], temp_list[1], temp_list[2], temp_list[3],
                        temp_list[4])
                    )
            del shoe_list[0]

    except FileNotFoundError:
        print("The file was not found.")

    return shoe_list


def capture_shoes():

    '''
    This function will allow a user to capture data
    about a shoe and use this data to create a shoe object
    and append this object inside the shoe list.
    '''

    print("Please enter the following details about the shoe: \n")

    country = input("Enter country: ")
    code = input("Enter code: ")
    product = input("Enter product: ")
    while True:
        try:
            cost = float(input("Enter cost: "))
            break
        except ValueError:
            print("Invalid input. Please enter a valid number for cost.")

    while True:
        try:
            quantity = int(input("Enter quantity: "))
            break
        except ValueError:
            print("Invalid input. Please enter a valid number for quantity.")

    shoe_list.append(Shoe(country, code, product, cost, quantity))

    print("\nShoe added successfully! \n")

    return shoe_list


def view_all():

    '''
    This function will iterate over the shoes list and
    print the details of the shoes returned from the __str__
    '''
    print("Shoes in stock:\n")
    for shoe in shoe_list:
        print(f"Product: {shoe}")


def re_stock():

    '''
    This function will find the shoe object with the lowest quantity,
    which is the shoes that need to be re-stocked. The user is asked if they
    want to add this quantity of shoes and then updates it.
    '''

    sorted_list = sorted(shoe_list, key=lambda shoe: int(shoe.get_quantity()))
    lowest = sorted_list[0]
    print(
        f"The shoe with the lowest quantity is: {lowest.product} with"
        f"quantity {lowest.quantity}"
        )

    while True:
        try:
            add_stock = input(
                "Do you want to add stock to this shoe? (yes/no): "
                ).lower()
            if add_stock not in ["yes", "no"]:
                raise ValueError
            break
        except ValueError:
            print("Invalid input. Please enter 'yes' or 'no'.")

    if add_stock.lower() == "yes":
        while True:
            try:
                quantity_to_add = int(input("Enter the quantity to add: "))
                lowest.quantity = str(int(lowest.quantity) + quantity_to_add)
                print(
                      f"\nStock updated for {lowest.product}. New quantity: ",
                      f"{lowest.quantity}\n"
                      )
                break
            except ValueError:
                print("Invalid input. Please enter a valid number.")

    for shoe in sorted_list:

        if int(shoe.get_quantity()) < int(lowest.get_quantity()):
            lowest = shoe

    for shoe in shoe_list:
        if shoe.code == lowest.code:
            shoe.quantity = lowest.quantity

    with open("inventory.txt", "w") as file:
        file.write("Country,Code,Product,Cost,Quantity\n")
        for shoe in shoe_list:
            file.write(f"{shoe}\n")

    return shoe_list


def search_shoe():

    '''
     This function will search for a shoe from the list
     using the shoe code and return this object so that it will be printed.
    '''

    shoe_code = input("Enter the shoe code to search: ")

    for shoe in shoe_list:
        if shoe.code == shoe_code:
            return f"The details of the shoe you searched for are: \n{shoe}"


def value_per_item():

    '''
    This function will calculate the total value for each item and
    print this information on the console for all the shoes.
    '''
    for shoe in shoe_list:
        value = float(shoe.get_cost()) * float(shoe.get_quantity())
        print(f"The total value for {shoe.product} is: {value}")


def highest_qty():

    '''
    Write code to determine the product with the highest quantity and
    print this shoe as being for sale.
    '''
    highest_shoe = max(shoe_list, key=lambda shoe: int(shoe.get_quantity()))

    print(
        f"{highest_shoe.product} is for sale with quantity ",
        f"{highest_shoe.quantity}"
        )


# ==========Main Menu=============
'''
Create a menu that executes each function above.
This menu should be inside the while loop. Be creative!
'''

# This will populate the shoe list with data from the inventory.txt file when
# the program starts.
shoes_list = read_shoes_data()

while True:
    user_choice = int(
        input(
                """\nWould you like to:

        1. Capture shoe data
        2. View all shoes
        3. Re-stock shoes
        4. Search for a shoe
        5. Calculate value per item
        6. View shoe with highest quantity
        7. Quit application

        Enter selection: """
        )
    )

    if user_choice == 1:
        capture_shoes()

    elif user_choice == 2:
        view_all()

    elif user_choice == 3:
        re_stock()

    elif user_choice == 4:
        print(search_shoe())

    elif user_choice == 5:
        value_per_item()

    elif user_choice == 6:
        highest_qty()

    elif user_choice == 7:
        print("Exiting application. Goodbye!")
        break
    else:
        print("Invalid selection. Please enter a number between 1 and 7.")
