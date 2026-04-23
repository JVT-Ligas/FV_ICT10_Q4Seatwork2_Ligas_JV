from pyscript import document

# Grade 10 Classmate System 
class Classmate:
    def __init__(self, name, section, favorite_subject):
        self.name = name
        self.section = section
        self.favorite_subject = favorite_subject

# Method to introduce the classmate and return a formatted string with their details
    def introduce(self):
        return (
            f"Hello, my name is {self.name}. "
            f"I am in section {self.section}, "
            f"and my favorite subject is {self.favorite_subject}."
        )

# Predefined classmates with their attributes (name, section, and favorite subject)
classmates = [
    Classmate("Jake", "Topaz", "Science"),
    Classmate("Fil", "Topaz", "P.E."),
    Classmate("Gio", "Topaz", "Math"),
    Classmate("Alex", "Topaz", "Math"),
    Classmate("Riso", "Topaz", "Social Studies"),
]

# Function to get the container element where players will be displayed 
def get_container():
    return document.getElementById("playersContainer")

# Function to clear the container before displaying new content 
def clear_container():
    get_container().innerHTML = ""

# Function to display a message in the container 
def display_message(message):
    container = get_container()
    container.innerHTML += f"<p>{message}</p>"

# Function to show all players and their introductions 
def show_players(event=None):
    clear_container()
    display_message("Current classmates and their introductions:")
    for classmate in classmates:
        display_message(classmate.introduce())

# Function to add a new player based on user input
def add_player(event=None):
    name_input = document.getElementById("name")
    section_input = document.getElementById("section")
    subject_input = document.getElementById("subject")

    name = name_input.value.strip()
    section = section_input.value.strip()
    favorite_subject = subject_input.value.strip()

    if not name or not section or not favorite_subject:
        display_message("Please enter a name, section, and favorite subject before adding a classmate.")
        return

    # Create a new Classmate instance and add it to the classmates list
    new_classmate = Classmate(name, section, favorite_subject)
    classmates.append(new_classmate)

    name_input.value = ""
    section_input.value = ""
    subject_input.value = ""

    # Display a message confirming the addition of the new classmate
    display_message("A new classmate has been added:")
    display_message(new_classmate.introduce())
    show_players()
