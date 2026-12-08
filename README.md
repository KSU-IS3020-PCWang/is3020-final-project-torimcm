# IS 3020 Final Project

## Student and Project Information

- Student name: Tori McManus.
- GitHub username: torimcm
- Project title: The Pet Care Manager.
- Application purpose: The Pet Care Manager helps pet owners keep track of their pets information, feeding schedules, and medications. It provides a simple way to organize pet care records in one place. 

## How to Run the Application
The required project files include pet_manager_manager.py, pets.json, and medications.csv. To run the application open the project in pycharm, ensure all files are located in the project folder, open pet_manager_manager.py, and click the Run button. The user can then interact with the application by choosing numbers listed. 

## Major Features
The application allows users to add new pets and store their information in a JSON file. Users can view all stored pet record, search for specific pet by name, and delete existing pet records. The application also allows users to add medication information for pets and store it in a CSV file. Users can view all medication records through the menu system. These features help pet owners organize and manage important pet care information.

## Python Concepts Used
List and dictionaries are used to store pet information before it is saved to a file. Conditionals are used to process user menu selection and determine which actions to perform. Loops are used to repeatedly display the menu until the user choose to exit the application. File persistence is implemented using a JSON file for pet records and a CSB file for medication records. Exception handling with try/except statements is used to prevent errors caused by invalid user input and missing files. 

## Data Files
The pets.json file stores information about each pet including the name, species, and age. This file allows pet information to remain available after the program is closed. The medications.CSV file stores medication records for pets. The fields include the pet name, medication name, dosage, and time to take. The file allows multiple medication records to be associated with pets and provides a simple way to manage schedules. 

## Testing Summary
It was tested by adding new pet records, viewing stored pets, searching for pets by name, and deleting pet records. Medication records were tested by adding medications and viewing the stored information in the CSV file. Input validation was tested by entering invalid values for menu selections and pet ages to ensure that try/except block handled errors correctly. File handling was also tested by verifying that data could be successfully saved to and loaded from both the JSON and CSV file. 

## AI Use
Microsoft copilot was used to help me improve the Pet Care Manager applicatipns after the original version was completed. AI assistance helped me add medication tracking with a CSV file, and improve documentation with comments. All AI suggestion were reviewed, tested, and modified as needed before being included in the final application. 
