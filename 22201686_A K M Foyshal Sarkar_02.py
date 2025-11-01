from OpenGL.GL import *
from OpenGL.GLUT import *
from OpenGL.GLU import *
import random
import time

# Window
win_width = 840
win_height = 840

# bar
bar_x = 330
bar_y = 31
bar_w = 290
bar_h = 31

# gems
gems_size = 17
gems_x = random.randint(gems_size, win_width - gems_size)

gems_y = win_height

gems_speed = 2.2

gems_color_list = [
    (1.0, 0.3, 0.0),(0.23, 0.9, 0.9),(0.9, 0.22, 0.9),(1.0, 1.0, 0.0), (0.0, 1.0, 1.0), (1.0, 0.0, 1.0),
    (1.0, 0.53, 0.1), (0.11, 1, 0.53), (1.0, 0.01, 0.51),
    (0.5, 0.0, 1.0), (0.03, 0.5, 1.0), (1.0, 0.81, 0.01),
    (0.0, 1, 0.81), (1.0, 0.42, 0.6), (0.61, 1.0, 0.22),
]

notun_clr = random.choice(gems_color_list)

game_score = 0
game_active = True
paused = False
prev_time = time.time()



def zone_bataw(x1, y1, x2, y2):
    dx = x2 - x1
    dy = y2 - y1
    if abs(dx) >= abs(dy):
        if dx >= 0 and dy >= 0:
            return 0
        elif dx >= 0 and dy < 0:
            return 3
        elif dx < 0 and dy < 0:
            return 4
        elif dx < 0 and dy > 0:
            return 7
    else:
        if dx >= 0 and dy >= 0:
            return 1
        elif dx >= 0 and dy < 0:
            return 2
        elif dx < 0 and dy < 0:
            return 5
        else:
            return 6
    return 0 



def zone0_te_jaw(x, y, zone):
    if zone == 0:
        return x, y
    
    elif zone == 5:
        return -y, -x
    elif zone == 2:
        return -y, x
    elif zone == 6:
        return y, -x
    elif zone == 4:
        return -x, -y
    elif zone == 7:
        return -x, y
    elif zone == 1:
        return y, x
    
    elif zone == 3:
        return x, -y
    
    else:
        return x, y  




def zone0_se_orgin_jaw(x, y, zone):
    if zone == 0:
        return x, y
   
    elif zone == 4:
        return -x, -y
    elif zone == 2:
        return -y, x
    elif zone == 5:
        return -y, -x
    elif zone == 1:
        return y, x

    elif zone == 3:
        return x, -y
    elif zone == 7:
        return -x, y
    elif zone == 6:
        return y, -x
    




def draw_line(x1, y1, x2, y2):
    
    if x1 == x2:
        y_start, y_end = sorted([y1, y2])
        glBegin(GL_POINTS)
        for y in range(y_start, y_end + 1):
            glVertex2i(int(x1), int(y))
        glEnd()
        return

    zone = zone_bataw(x1, y1, x2, y2)
    x1_zone, y1_zone = zone0_te_jaw(x1, y1, zone)
    x2_zone, y2_zone = zone0_te_jaw(x2, y2, zone)

    if abs(x2_zone - x1_zone) >= abs(y2_zone - y1_zone):
        if x1_zone > x2_zone:
            x1_zone, x2_zone = x2_zone, x1_zone
            y1_zone, y2_zone = y2_zone, y1_zone

        dx = x2_zone - x1_zone
        dy = y2_zone - y1_zone
        d = 2 * dy - dx
        dE = 2 * dy
        dNE = 2 * (dy - dx)

        x = x1_zone
        y = y1_zone

        glBegin(GL_POINTS)
        while x <= x2_zone:
            real_x, real_y = zone0_se_orgin_jaw(x, y, zone)
            glVertex2i(int(real_x), int(real_y))
            if d > 0:
                d += dNE
                y += 1
            else:
                d += dE
            x += 1
        glEnd()
    else:
     
        if y1_zone > y2_zone:
            x1_zone, x2_zone = x2_zone, x1_zone
            y1_zone, y2_zone = y2_zone, y1_zone

        dx = x2_zone - x1_zone
        dy = y2_zone - y1_zone
        d = 2 * dx - dy
        dE = 2 * dx
        dNE = 2 * (dx - dy)

        x = x1_zone
        y = y1_zone

        glBegin(GL_POINTS)
        while y <= y2_zone:
            real_x, real_y = zone0_se_orgin_jaw(x, y, zone)
            glVertex2i(int(real_x), int(real_y))
            if d > 0:
                d += dNE
                x += 1
            else:
                d += dE
            y += 1
        glEnd()




def gems_akaw(cx, cy, size):
    glColor3f(*notun_clr)
    draw_line(cx, cy + size, cx + size, cy)
    draw_line(cx + size, cy, cx, cy - size)
    draw_line(cx, cy - size, cx - size, cy)
    draw_line(cx - size, cy, cx, cy + size)


def bar_akaw(x, y, w, h):
    if not game_active:
        glColor3f(1.0, 0.0, 0.0) 
    else:
        glColor3f(1.0, 1.0, 1.0)  

    
    draw_line(x, y + h, x + w, y + h) #uporer
    draw_line(x + w - h, y, x + h, y)   # bottom
    draw_line(x + w, y + h, x + w - h, y) #right
    draw_line(x + h, y, x, y + h) # left


def chaluuuu__karo(center_x, center_y, length, paused_hai):
    if paused_hai:
        draw_line(center_x - length // 2, center_y - length // 2, center_x + length // 2, center_y)
        draw_line(center_x + length // 2, center_y, center_x - length // 2, center_y + length // 2)
        draw_line(center_x - length // 2, center_y + length // 2, center_x - length // 2, center_y - length // 2)

       
        
    else:
        draw_line(center_x - length // 4, center_y + length // 2, center_x - length // 4, center_y - length // 2)
        draw_line(center_x + length // 4, center_y + length // 2, center_x + length // 4, center_y - length // 2)
        
def top_view():
    top_y = 800
    button_size = 30

    # Left Arrow
    glColor3f(0.0, 1.0, 1.0)
    draw_line(40, top_y, 70, top_y + 15)
    draw_line(40, top_y, 70, top_y - 15)
    draw_line(40, top_y, 85, top_y)

    #  X
    glColor3f(1.0, 0.0, 0.0)
    cross_x = 780
    draw_line(cross_x, top_y + 10, cross_x + 30, top_y - 10)
    draw_line(cross_x, top_y - 10, cross_x + 30, top_y + 10)

    # || |>
    glColor3f(1.0, 0.5, 0.0)
    chaluuuu__karo(420, 790, 20,  paused)  # play button ke liye
# Display

def display():
    glClear(GL_COLOR_BUFFER_BIT)
    bar_akaw(bar_x, bar_y, bar_w, bar_h)
    if game_active:
        gems_akaw(gems_x, gems_y, gems_size)
    top_view()
    glColor3f(1.0, 0.5, 0.0) 
    
    glutSwapBuffers()



def box_collision(a, b):
    return (
        a['x'] < b['x'] + b['w'] and a['x'] + a['w'] > b['x'] and
        a['y'] < b['y'] + b['h'] and a['y'] + a['h'] > b['y']
    )

# Keyboard

def special_keys(key, *_):
    global bar_x
    if key == GLUT_KEY_LEFT:
        bar_x = max(0, bar_x - 15)
    if key == GLUT_KEY_RIGHT:
        bar_x = min(win_width - bar_w, bar_x + 15)

def key_press(key, x, y):
    global bar_x, paused, prev_time
    if not game_active:
        return
    if key == b'a' or key == GLUT_KEY_LEFT:
        bar_x = max(0, bar_x - 15)
    elif key == b'd' or key == GLUT_KEY_RIGHT:
        bar_x = min(win_width - bar_w, bar_x + 15)
    elif key == b' ':
        paused = not paused
        prev_time = time.time()
        print("Paused" if paused else "Resumed")



def mouse_click(button, state, x, y):
    global gems_x, gems_y, gems_speed, game_score, game_active, paused, bar_x, notun_clr, prev_time
    y = win_height - y 

    if button == GLUT_LEFT_BUTTON and state == GLUT_DOWN:
        
        if 40 <= x <= 85 and 785 <= y <= 815:
            game_score = 0
            bar_x = 330
            gems_x = random.randint(gems_size, win_width - gems_size)
            gems_y = win_height
            gems_speed = 2.2
            game_active = True
            paused = False
            prev_time = time.time()
            print("Restarted!!Starting Over")
        # Play/Pause button
        elif 410 <= x <= 430 and 780 <= y <= 800:
            paused = not paused
            prev_time = time.time()
            print("Paused" if paused else "Resumed")
        # X button
        elif 780 <= x <= 810 and 790 <= y <= 810:
            print(f"Goodbye! Final Score: {game_score}")
            glutLeaveMainLoop()

#

def update():
    global gems_y, game_score, gems_speed, notun_clr, gems_x, game_active, prev_time
    if not game_active or paused:
        return
    current_time = time.time()
    dt = current_time - prev_time
    prev_time = current_time

    gems_y -= dt * gems_speed * 90

    player = {'x': bar_x, 'y': bar_y, 'w': bar_w, 'h': bar_h}
    dhorse = {'x': gems_x - gems_size, 'y': gems_y - gems_size, 'w': gems_size*2, 'h': gems_size*2}

    if gems_y < 0:
        print(f"Game Over! Final Score: {game_score}")
        game_active = False
    elif box_collision(player, dhorse):
        game_score += 1
        print(f"Score: {game_score}")
        gems_y = win_height
        gems_x = random.randint(gems_size, win_width - gems_size)
        notun_clr = random.choice(gems_color_list)
        gems_speed = min(gems_speed + 0.15, 10.0)

    glutPostRedisplay()

# Main function

def init():
    glutInit()
    glutInitDisplayMode(GLUT_DOUBLE | GLUT_RGB)
    glutInitWindowSize(win_width, win_height)
    glutCreateWindow(b"Catch the diamond")
    glClearColor(0.0, 0.0, 0.0, 1.0)
    gluOrtho2D(0, win_width, 0, win_height)
    glutDisplayFunc(display)
    glutIdleFunc(update)
    glutKeyboardFunc(key_press)
    glutSpecialFunc(special_keys)
    glutMouseFunc(mouse_click)
    glutMainLoop()

if __name__ == '__main__':
    init()
