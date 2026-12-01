import json


def main():
    while True:
        print("\n\t\t-------------------------------")
        print("\n\t\t\tExpence Tracker")
        print("\n\t\t-------------------------------")
        print("\n\t\t1. Add Expense")
        print("\n\t\t2. Veiw Expense")
        print("\n\t\t3. Delete Expense")
        print("\n\t\t4. Exit")
        print("\n\t\t-------------------------------")

        #catching error
        try:
            choice=int(input("\n\t\t Please enter your choice: "))

        except ValueError:
            print("\n\t\tPlease enter the choice in number")
            continue

        if choice<1 or choice>4:
            print("\n\t\tPlease Enter the choice (1-4) not other!")
            continue
        # matching choice
        match choice:
            case 1:
                add_expense()

            case 2:
                view_expense()

            case 3:
                delete_expense()

            case 4:
                return

            case _:
                print("\n\t\tError")

#creating a list 
def load_expense():
    try: 
        with open("expense.json", 'r') as file:
            return json.load(file)

    except FileNotFoundError:
        return []
    
expenses = load_expense()


#creating function to add expense
def add_expense():


    print("\n\t\t-------------------------------")
    print("\n\t\t\tAdd Expence")
    print("\n\t\t-------------------------------")

    try:
        amount= float(input("Enter Amount: "))

    except ValueError:
        print("Enter amount in numbers not in words!")
        return

    if amount <= 0:
        print("Please enter positive number ") 
        return
    

    category= input("Enter category: ")
    date= input("Enter date: ")
    description= input("Enter description: ")
    
    
    expense={
        "amount": amount,
        "category": category,
        "date": date,
        "description": description
    }

    #Adding the disctionary in the list
    expenses.append(expense)

    with open("expense.json", 'w') as file:
        json.dump(expenses, file, indent=4)
        
    

#creating function to view expense
def view_expense():
    print("\n\t\t-------------------------------")
    print("\n\t\t\tView Expence")
    print("\n\t\t-------------------------------")    


    try:
        with open("expense.json", 'r') as file:
            data=json.load(file) 

    except FileNotFoundError:
        print("The file doesn't exist.")
        return

    if not data:
        print("The file is empty")
        return
    total_expense=0
    for expense in data:
        print("amount: ",expense["amount"])
        print("category: ",expense["category"])
        print("date: ",expense["date"])
        print("description: ",expense["description"])
        print("\n")

        total_expense += expense["amount"]
    print("\n\t\t-------------------------------")
    print("\t\tTotal Expense: ",total_expense)
    print("\n\t\t-------------------------------")

       

#creating function to delete expense
def delete_expense():
    print("\n\t\t-------------------------------")
    print("\n\t\t\tDelete Expence")
    print("\n\t\t-------------------------------")

    try:
        n= int(input("Enter the  index you wanna delete: ")) 

    except ValueError:
        print("Please enter in integer!")
        return


    try:
        with open("expense.json", 'r') as file:
            data=json.load(file) 
    
    except FileNotFoundError:
        print("The file doesn't exist.")
        return

    if not data:
        print("The file is empty")
        return

    if n>0 and n<=len(data):
        data.pop(n-1)
        print("The data was poped!")

    else:
        print("this index doesn't exist")

    with open("expense.json", "w") as file:
        json.dump(data, file, indent=4)
    

if __name__ == "__main__":
    main()