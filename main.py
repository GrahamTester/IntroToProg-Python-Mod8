# ------------------------------------------------------------------------------------------------- #
# Title: main.py
# # Description: A collection of classes for managing the application
# ChangeLog: (Who, When, What)
# RRoot,1.5.2030,Created Script
# JGraham,11.30.2026,Adapted script from Starter File
# ------------------------------------------------------------------------------------------------- #

import data_classes as data
import processing_classes as processing
import presentation_classes as presentation

# Beginning of the main body of this script
employees = (processing.FileProcessor.read_employee_data_from_file
             (file_name=data.FILE_NAME,
              employee_data=data.employees,
              employee_type=data.Employee()))

# Repeat the following tasks
while True:
    presentation.IO.output_menu(menu=data.MENU)

    menu_choice = presentation.IO.input_menu_choice()

    if menu_choice == "1":  # Display current data
        try:
            presentation.IO.output_employee_data(employee_data=employees)
        except Exception as e:
            presentation.IO.output_error_messages(e)
        continue

    elif menu_choice == "2":  # Get new data (and display the change)
        try:
            employees = (presentation.IO.input_employee_data
                         (employee_data=employees,
                          employee_type=data.Employee()))
            presentation.IO.output_employee_data(employee_data=employees)
        except Exception as e:
            presentation.IO.output_error_messages(e)
        continue

    elif menu_choice == "3":  # Save data in a file
        try:
            (processing.FileProcessor.write_employee_data_to_file
             (file_name=data.FILE_NAME,
              employee_data=employees))
            print(f"Data was saved to the {data.FILE_NAME} file.")
        except Exception as e:
            presentation.IO.output_error_messages(e)
        continue

    elif menu_choice == "4":  # End the program
        break  # out of the while loop
