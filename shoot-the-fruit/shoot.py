from random import randint
apple = Actor("apple")

hits_count = 0
shots_count = 0

def draw():
    screen.clear()
    apple.draw()

def place_apple():
    apple.x = randint(10, 800)
    apple.y = randint(10, 600)


def on_mouse_down(pos):
    global hits_count
    global shots_count

    shots_count = shots_count + 1

    if apple.collidepoint(pos):
        hits_count = hits_count + 1
        print("good shot!")
        print("you have hit ", hits_count, " fruit")
        place_apple()
    else:
        print("you missed")
        missed_count = shots_count - hits_count
        print("you have missed ", missed_count, " fruit")
        # quit()

place_apple()