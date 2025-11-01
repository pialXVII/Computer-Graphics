

from OpenGL.GL import *
from OpenGL.GLU import *
from OpenGL.GLUT import *
import random




WINDOW_W, WINDOW_H = 800, 600
sky_val       = 0.0
SKY_STEP      = 0.03
RAIN_COUNT    = 150
DROP_SPEED    = 0.022          
DRIFT_STEP    = 0.0025        
DRIFT_LIMIT   = 0.02
drift         = 0.0            


rain_drops = [(random.uniform(-2.5, 2.0), random.uniform(-2.0, 2.5))
              for _ in range(RAIN_COUNT)]

def set_sky():
    glClearColor(sky_val, sky_val, sky_val, 1.0)
    glClear(GL_COLOR_BUFFER_BIT)

def contrasting_colour():
    if sky_val < 0.5:
        return (0.1, 0.35, 1.0)
    else:
        return (0.0, 0.2, 0.7)

def draw_ground():
    

    glColor3f(0.76, 0.60, 0.42)

    glBegin(GL_TRIANGLES)
   
    glVertex2f(-1.0, -1.0); glVertex2f( 1.0, -1.0); glVertex2f( 1.0, 0.0)
    glVertex2f(-1.0, -1.0); glVertex2f( 1.0, 0.0 ); glVertex2f(-1.0, 0.0)
    glEnd()

    # Left side ground
    glColor3f(0.0, 0.5, 0.0)
    glBegin(GL_TRIANGLES)
    glVertex2f(-1.0, 0.0); glVertex2f(-1.0, -0.25); glVertex2f(-0.3, 0.0)
    glVertex2f(-1.0, -0.25); glVertex2f(-0.3, -0.25); glVertex2f(-0.3, 0.0)
    glEnd()

    # Right side ground
    glColor3f(0.0, 0.5, 0.0)
    glBegin(GL_TRIANGLES)
    glVertex2f(1.0, 0.0); glVertex2f(1.0, -0.25); glVertex2f(0.3, 0.0)
    glVertex2f(1.0, -0.25); glVertex2f(0.3, -0.25); glVertex2f(0.3, 0.0)
    glEnd()

def draw_house():
    # box
    glColor3f(0.96, 0.89, 0.71)
    glBegin(GL_TRIANGLES)
    glVertex2f(-0.30, -0.6); glVertex2f( 0.3, -0.6); glVertex2f( 0.3,  0.0)
    glVertex2f(-0.3, -0.6); glVertex2f( 0.3,  0.0); glVertex2f(-0.3,  0.0)
    glEnd()

   


    # roof 
    glColor3f(0.55, 0.27, 0.07)
    glBegin(GL_TRIANGLES)
    glVertex2f(0.00, 0.0); glVertex2f(0.0, 0.2); glVertex2f(0.50, 0.0)
    glVertex2f(0.00, 0.0); glVertex2f(0.0, 0.2); glVertex2f(-0.50, 0.0)
    glEnd()




    # door 
    glColor3f(0.4, 0.2, 0.1)
    glBegin(GL_TRIANGLES)
    glVertex2f(-0.05, -0.2); glVertex2f( 0.05, -0.6); glVertex2f( 0.05, -0.2)
    glVertex2f(-0.05, -0.6); glVertex2f( 0.05, -0.6); glVertex2f(-0.05, -0.2)
    glEnd()

    # window 
    glColor3f(0.1, 0.6, 0.9)
    glBegin(GL_TRIANGLES)
    glVertex2f(0.15, -0.3); glVertex2f(0.25, -0.3); glVertex2f(0.25, -0.2)
    glVertex2f(0.15, -0.3); glVertex2f(0.25, -0.2); glVertex2f(0.15, -0.2)
    glEnd()

    

    # window 2
    glColor3f(0.1, 0.6, 0.9)
    glBegin(GL_TRIANGLES)
    glVertex2f(-0.15, -0.3); glVertex2f(-0.25, -0.3); glVertex2f(-0.25, -0.2)
    glVertex2f(-0.15, -0.3); glVertex2f(-0.25, -0.2); glVertex2f(-0.15, -0.2)
    glEnd()

    # lines for left window
    if sky_val > 0.5:
        glColor3f(0.0, 0.0, 0.0) 
    else:
        glColor3f(1.0, 1.0, 1.0) 
    glBegin(GL_LINES)
    glVertex2f(-0.15, -0.25); glVertex2f(-0.25, -0.25)  
    glVertex2f(-0.20, -0.30); glVertex2f(-0.20, -0.20)  
    
    glVertex2f(0.15, -0.25); glVertex2f(0.25, -0.25)  
    glVertex2f(0.20, -0.30); glVertex2f(0.20, -0.20)  
    glEnd()

def draw_trees():
    glColor3f(0.0, 0.2, 0.0)
    glBegin(GL_TRIANGLES)

    # Tree 1 
    glVertex2f(0.85, 0.0)
    glVertex2f(0.75, 0.3)
    glVertex2f(0.65, 0.0)

    glVertex2f(0.65, 0.15)
    glVertex2f(0.75, 0.45)
    glVertex2f(0.85, 0.15)

    glVertex2f(0.65, 0.3)
    glVertex2f(0.75, 0.6)
    glVertex2f(0.85, 0.3)

    # Tree 2 
    glVertex2f(0.55, 0.0)
    glVertex2f(0.45, 0.3)
    glVertex2f(0.35, 0.0)

    glVertex2f(0.35, 0.15)
    glVertex2f(0.45, 0.45)
    glVertex2f(0.55, 0.15)

    glVertex2f(0.35, 0.3)
    glVertex2f(0.45, 0.6)
    glVertex2f(0.55, 0.3)

    # Tree 3 
    glVertex2f(0.25, 0.0)
    glVertex2f(0.15, 0.3)
    glVertex2f(0.05, 0.0)

    glVertex2f(0.25, 0.15)
    glVertex2f(0.15, 0.45)
    glVertex2f(0.05, 0.15)

    glVertex2f(0.25, 0.3)
    glVertex2f(0.15, 0.55)
    glVertex2f(0.05, 0.3)

    # Tree 4 
    glVertex2f(-0.05, 0.0)
    glVertex2f(-0.15, 0.3)
    glVertex2f(-0.25, 0.0)

    glVertex2f(-0.25, 0.15)
    glVertex2f(-0.15, 0.45)
    glVertex2f(-0.05, 0.15)

    glVertex2f(-0.25, 0.3)
    glVertex2f(-0.15, 0.55)
    glVertex2f(-0.05, 0.3)

    # Tree 5 
    glVertex2f(-0.35, 0.0)
    glVertex2f(-0.45, 0.3)
    glVertex2f(-0.55, 0.0)

    glVertex2f(-0.55, 0.15)
    glVertex2f(-0.45, 0.45)
    glVertex2f(-0.35, 0.15)

    glVertex2f(-0.55, 0.3)
    glVertex2f(-0.45, 0.6)
    glVertex2f(-0.35, 0.3)

    # Tree 6
    glVertex2f(-0.65, 0.0)
    glVertex2f(-0.75, 0.3)
    glVertex2f(-0.85, 0.0)

    glVertex2f(-0.85, 0.15)
    glVertex2f(-0.75, 0.45)
    glVertex2f(-0.65, 0.15)

    glVertex2f(-0.85, 0.3)
    glVertex2f(-0.75, 0.6)
    glVertex2f(-0.65, 0.3)

    glEnd()


def draw_rain():
    r, g, b = contrasting_colour()
    glColor3f(r, g, b)
    glBegin(GL_LINES)
    for x, y in rain_drops:
        glVertex2f(x, y)
        glVertex2f(x + drift * 8, y - 0.06)
    glEnd()


def display():
    set_sky()
    draw_trees()
    draw_ground()
    draw_house()
    
    draw_rain()
    
    glutSwapBuffers()

def idle():
    global rain_drops
    for i, (x, y) in enumerate(rain_drops):
        y -= DROP_SPEED
        x += drift
        
        if y < -1.0:
            y = random.uniform(-2.5, 2.0)
            x =  random.uniform(-2.0, 2.5)
        rain_drops[i] = (x, y)
    glutPostRedisplay()

def special_keys(key, *_):
    global drift
    if key == GLUT_KEY_LEFT  and drift > -DRIFT_LIMIT:
        drift -= DRIFT_STEP
    if key == GLUT_KEY_RIGHT and drift <  DRIFT_LIMIT:
        drift += DRIFT_STEP

def normal_keys(key, *_):
    global sky_val

    
    if key in (b'd', b'D'):
        sky_val += SKY_STEP
        if sky_val > 1.0:
            sky_val = 1.0  

        print("Day")
    if key in (b'n', b'N'):
        sky_val -= SKY_STEP
        if sky_val < 0.0:
            sky_val = 0.0
        print("Night")

# ============================= main ========================================
def main():
    glutInit()
    glutInitDisplayMode(GLUT_DOUBLE | GLUT_RGBA)
    glutInitWindowSize(WINDOW_W, WINDOW_H)
    glutCreateWindow(b"House in the Rain")
    glutDisplayFunc(display)
    glutIdleFunc(idle)
    glutSpecialFunc(special_keys)
    glutKeyboardFunc(normal_keys)
    glutMainLoop()

if __name__ == "__main__":
    main()




# from OpenGL.GL      import *
# from OpenGL.GLU     import *
# from OpenGL.GLUT    import *
# import random
# import time


# BACKGROUND        = (0.0, 0.0, 0.0)  
# PARTICLES         = []                
# BASE_SPEED        = 0.012               
# PAUSED            = False              
# BLINK_shuru     = False             
# BLINK_VISIBLE     = True             
# BLINK_LAST_SWITCH = 0.0                
# BLINK_HALF_PERIOD = 0.5             


# class Particle:
   
#     SIZE = 11.11  
#     def __init__(self, x, y):
#         self.x = x
#         self.y = y
#         self.color = [random.random(), random.random(), random.random()]
#         self.vx = random.choice([-BASE_SPEED, BASE_SPEED])
#         self.vy = random.choice([-BASE_SPEED, BASE_SPEED])

#     def update(self):
        
#         global PAUSED
#         if PAUSED:
#             return
       
#         self.x += self.vx
#         self.y += self.vy
        
#         if self.x < -1.0 or self.x > 1.0:
#             self.vx = -self.vx
#             self.x = max(min(self.x, 1.0), -1.0)
        
#         if self.y < -1.0 or self.y > 1.0:
#             self.vy = -self.vy
#             self.y = max(min(self.y, 1.0), -1.0)

#     def draw(self):
        
#         if BLINK_shuru and not BLINK_VISIBLE:
#             return
#         glColor3f(*self.color)
#         glBegin(GL_POINTS)
#         glVertex2f(self.x, self.y)
#         glEnd()



# def display():
    
#     glClearColor(*BACKGROUND, 1.0)
#     glClear(GL_COLOR_BUFFER_BIT | GL_DEPTH_BUFFER_BIT)

#     glPointSize(Particle.SIZE)
#     for particle in PARTICLES:
#         particle.draw()

#     glutSwapBuffers()


# def idle():
    
#     global BLINK_VISIBLE, BLINK_LAST_SWITCH

    
#     for particle in PARTICLES:
#         particle.update()

#     if BLINK_shuru and not PAUSED:
#         now = time.time()
#         if now - BLINK_LAST_SWITCH >= BLINK_HALF_PERIOD:
#             BLINK_VISIBLE = not BLINK_VISIBLE
#             BLINK_LAST_SWITCH = now

#     glutPostRedisplay()


# def keyboard(key, x, y):
    
#     global PAUSED
#     if key == b' ':
#         PAUSED = not PAUSED
#         print("space pressed, PAUSED =", PAUSED)


# def special_keys(key, x, y):
    
#     if PAUSED:
#         return
#     speed_up= 1.15
#     slow_down = 0.70

#     if key == GLUT_KEY_UP:
#         for particle in PARTICLES:
#             particle.vx *= speed_up
#             particle.vy *= speed_up
#         print("Speed Up")
#     elif key == GLUT_KEY_DOWN:
#         for particle in PARTICLES:
#             particle.vx *= slow_down
#             particle.vy *= slow_down
#         print("Speed Down")



# def mouse(button, state, x, y):
    
#     global BLINK_shuru, BLINK_VISIBLE, BLINK_LAST_SWITCH
#     if state != GLUT_DOWN or PAUSED:
#         return

#     if button == GLUT_RIGHT_BUTTON:

#         viewport = glGetIntegerv(GL_VIEWPORT)
#         gl_x = (x / viewport[2]) * 2.0 - 1.0
#         gl_y = 1.0 - (y / viewport[3]) * 2.0
#         PARTICLES.append(Particle(gl_x, gl_y))
#         print("mouse right")    

#     elif button == GLUT_LEFT_BUTTON:
      
#         BLINK_shuru = not BLINK_shuru
#         BLINK_VISIBLE = True 
#         BLINK_LAST_SWITCH = time.time()  
#         print("mouse left")


# def main():

#     glutInit()
#     glutInitDisplayMode(GLUT_RGBA | GLUT_DOUBLE | GLUT_DEPTH)
#     glutInitWindowSize(700, 450)
#     glutCreateWindow(b"Amazing Box ")

   
#     glutDisplayFunc(display)
#     glutIdleFunc(idle)
#     glutKeyboardFunc(keyboard)
#     glutSpecialFunc(special_keys)
#     glutMouseFunc(mouse)

#     glutMainLoop()



# if __name__ == "__main__":
#     main()

