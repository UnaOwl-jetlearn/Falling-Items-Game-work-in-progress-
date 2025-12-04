import pgzrun, random

WIDTH = 800
HEIGHT = 500

plastic = ["battery.png","chipbag.png","plasticbag.png","waterbottle.png"]
items = []

final_level = 6
current_level = 1
start_speed = 10

def update():
    global items,plastic
    if len(items) == 0:
       make_item(current_level)


def draw():
    global items,plastic
    screen.clear()
    screen.blit("background.png", (0,0))
    for i in items:
        i.draw()

def make_item(number_of_extra_items):
    #Adding the items to the levels
    #Creating items for each level
    items_create = get_option_to_create(number_of_extra_items)
    new_items = create_items(items_create)
    # How the items appear on screen and the spacing
    #layout_items(new_items)
    # How the Items fall
   # animate_items(new_items)
    return new_items

def get_option_to_create(number_of_extra_items):
    #Chooses random items from the plastic list and allways keeps the paperbag
    items_create = ["paperbag.png"]
    #Extra items is the items in additon to the paperbag depending on the level
    for i in range(0,number_of_extra_items):
        random_option = random.choice(plastic)
        items_create.append(random_option)
    return items_create 

def create_items(items_create):
    # creates the items from the list and loads them in the game 
    new_items = []
    for i in items_create:
        object = Actor(i)
        new_items.append(object)
    return new_items

    



pgzrun.go()