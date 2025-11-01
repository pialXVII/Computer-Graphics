from OpenGL.GL import *
from OpenGL.GLUT import *
from OpenGL.GLU import *
import math
import random

# cam-related variables
camera_pos = (0, 500, 500)

fovY = 120  # Field of view
GRID_LENGTH = 600  # Length of grid lines
rand_var = 423

# Player
player_obostan = [422, 423, 0]  
player_orientation = 0  
player_health = 5  
first_person_view = False  
active_bullets = []  
game_over_flag = False  
current_score = 0  
missed_bullet_count = 0  
cheat_mode_chalu = False  
auto_follow_korbe = False  
last_fired_time = 0  

current_time = 0  


def generate_random_enemy():
    return [random.randint(50, 600), random.randint(50, 600), 1.0, True]


enemy_obostan = [generate_random_enemy() for _ in range(5)]

class Bullet:
    
    
    def __init__(self, x, y, z, angle):
        self.angle = angle
        self.x = x
        self.z = z
        self.y = y
        

    def notun_obstan(self):
        
        dy = math.sin(math.radians(self.angle)) * 10
        dx = math.cos(math.radians(self.angle)) * 10
       
        self.y += dy
        self.x += dx
        
        
        




def is_collision(bullet, enemy):


    
    
    distance = math.hypot(bullet.x - enemy[0], bullet.y - enemy[1])  
    
    
    
    
    
    if distance < 30:  
  
        return True
    
    return False

def draw_character():
    glPushMatrix()
    glTranslatef(player_obostan[0], player_obostan[1], player_obostan[2])

    if game_over_flag:
        glRotatef(-90, 1, 0, 0)  
    else:
        glRotatef(player_orientation, 0, 0, 1)  
        glRotatef(90, 0, 0, 1)   

   # Legs
    glColor3f(0.99, 0.5, 0.2)
    for dx in [-10, 10]:  
        glPushMatrix()
        glTranslatef(dx, 0, 40)  
        glRotatef(180, 1, 0, 0)  
        
        
        quadric = gluNewQuadric()
        gluCylinder(quadric, 7, 4, 40, 100, 100)  #end 1, end 2, height, slices, stacks
        
        glPopMatrix()




    #body
    glColor3f(0.04, 1.0, 1.0)
    glPushMatrix()
    glTranslatef(0, 0, 20)
    glutSolidCube(90)
    
    glPopMatrix()



    #head
    glColor3f(1.0, 0.81, 0.64)
    glPushMatrix()
    glTranslatef(0, 0, 90)
    
    gluSphere(gluNewQuadric(), 20, 20, 20)
    
    glPopMatrix()



    #arms
    glColor3f(0.6, 1.0, 0.29)
    
    for dx in [-25, 25]:  #arms
        
        glPushMatrix()
        glTranslatef(dx, 0, 60) 
        
        glRotatef(90, 1, 0, 0)  
        
        quadric = gluNewQuadric()
        gluCylinder(quadric, 5, 3, 40, 20, 20)  
        
        glPopMatrix()




    #gun
    glColor3f(0.52, 0.51, 0.53)  
    glPushMatrix()
    glTranslatef(0, -15, 60)  
    glRotatef(90, 1, 0, 0)  
    
    quadric = gluNewQuadric()
    gluCylinder(quadric, 5, 5, 30, 20, 20)  #base radius, top radius, length
    
    
    glPopMatrix()

    glPopMatrix()

def draw_enemies():
    for x, y, scale, _ in enemy_obostan:
        glPushMatrix()
        glTranslatef(x, y, 30)
        glScalef(scale, scale, scale)

        # Body
        glColor3f(1, 0.5, 0.2)
        quadric = gluNewQuadric()
        gluSphere(quadric, 20, 20, 20)

        # Head
        glTranslatef(0, 0, 40)
        glColor3f(0.52, 0.3, 0.1)
        gluSphere(quadric, 15, 20, 20)

        glPopMatrix()

def setupcam():
    global player_obostan, player_orientation, first_person_view
    global cheat_mode_chalu, auto_follow_korbe, camera_pos, current_time

    glMatrixMode(GL_PROJECTION)
    glLoadIdentity()
    gluPerspective(fovY, 100.0 / 80.0, 0.1, 1500)

    glMatrixMode(GL_MODELVIEW)
    glLoadIdentity()

    if first_person_view:
       
        px, py, pz = player_obostan 
        head_height = 90  
        gun_offset = 20  
        angle_in_radians = math.radians(player_orientation)

       
        camera_x = px + math.cos(angle_in_radians) * gun_offset
        camera_y = py + math.sin(angle_in_radians) * gun_offset
        camera_z = pz + head_height + 20  

        
        look_x = px + math.cos(angle_in_radians) * 100  
        look_y = py + math.sin(angle_in_radians) * 100
        look_z = pz + head_height  

        if cheat_mode_chalu and auto_follow_korbe:
            
            
                
                angle_rad = math.radians(player_orientation)
                camX = px + math.cos(angle_rad) * gun_offset
                camY = py + math.sin(angle_rad) * gun_offset
                camZ = pz + head_height + 20
                camera_pos = (camX, camY, camZ)  

            
                look_x = px + math.cos(angle_in_radians) * 100
                look_y = py + math.sin(angle_in_radians) * 100
                look_z = pz + head_height  

                gluLookAt(camera_x, camera_y, camera_z, 
                  look_x, look_y, look_z,  
                  0, 0, 1)  
        if cheat_mode_chalu and not auto_follow_korbe:
            look_x = px
            look_y = -py 
            gluLookAt(camera_x, camera_y, camera_z,  
                  look_x, look_y, look_z,  
                  0, 0, 1)

        

        if not cheat_mode_chalu:
            look_x = px + math.cos(angle_in_radians) * 100
            look_y = py + math.sin(angle_in_radians) * 100
            look_z = pz + head_height  # Camera looks at where the player is facing
            gluLookAt(camera_x, camera_y, camera_z,  # Camera position (fixed on player’s head)
                      look_x, look_y, look_z,  # Look-at target (player’s head level)
                      0, 0, 1)

    else:
        # Third-person view
        x, y, z = camera_pos  
        look_at_x = player_obostan[0]  
        look_at_y = player_obostan[1]
        look_at_z = player_obostan[2]

     
        gluLookAt(x, y, z,              
                  500, 500, 0,  
                  0, 0, 1)  




def draw_text(x, y, text, font=GLUT_BITMAP_HELVETICA_18):
    glColor3f(1, 1, 1)
    glMatrixMode(GL_PROJECTION)
    glPushMatrix()
    glLoadIdentity()
    gluOrtho2D(0, 1000, 0, 800)
    glMatrixMode(GL_MODELVIEW)
    glPushMatrix()
    glLoadIdentity()
    glRasterPos2f(x, y)
    for ch in text:
        glutBitmapCharacter(font, ord(ch))
    glPopMatrix()
    glMatrixMode(GL_PROJECTION)
    glPopMatrix()
    glMatrixMode(GL_MODELVIEW)


def draw_shapes():

    glPushMatrix()  
    glColor3f(1, 0, 0)
    glTranslatef(0, 0, 0)  
    glutSolidCube(60) 
    glTranslatef(0, 0, 100) 
    glColor3f(0, 1, 0)
    glutSolidCube(60) 

    glColor3f(1, 1, 0)
    glScalef(2, 2, 2)
    gluCylinder(gluNewQuadric(), 40, 5, 150, 10, 10)  
    glTranslatef(100, 0, 100) 
    glRotatef(90, 0, 1, 0)  
    gluCylinder(gluNewQuadric(), 40, 5, 150, 10, 10)

    glColor3f(0, 1, 1)
    glTranslatef(300, 0, 100) 
    gluSphere(gluNewQuadric(), 80, 10, 10)  # parameters are: quadric, radius, slices, stacks

    glPopMatrix()  


def showScreen():
    glClear(GL_COLOR_BUFFER_BIT | GL_DEPTH_BUFFER_BIT)
    glLoadIdentity()  
    glViewport(0, 0, 1000, 800)  
    setupcam()


    
    glPointSize(10)
    glBegin(GL_POINTS)
    glVertex3f(-GRID_LENGTH, GRID_LENGTH, 0)
    glEnd()

    # grid and boundaries
    glPushMatrix()
    sq_size = 50
    for i in range(22):  
        for j in range(22):  
            if (i + j) % 2 == 0:
                glColor3f(0.7, 0.5, 0.95)
            else:
                glColor3f(1, 1, 1)
            glBegin(GL_QUADS)
            glVertex3f(j * sq_size, i * sq_size, 0)
            glVertex3f((j + 1) * sq_size, i * sq_size, 0)
            glVertex3f((j + 1) * sq_size, (i + 1) * sq_size, 0)
            glVertex3f(j * sq_size, (i + 1) * sq_size, 0)
            glEnd()
    glPopMatrix()

    #  boundaries
    bound_h = 100  
    grid_sixe = 1100

    # Drawing walls 
    glColor3f(1.0, 0.02, 1.0)
    glBegin(GL_QUADS)
    glVertex3f(0, 0, 0)
    glVertex3f(grid_sixe, 0, 0)
    glVertex3f(grid_sixe, 0, bound_h)
    glVertex3f(0, 0, bound_h)
    glEnd()

    glColor3f(0.03, 1.0, 0.05)
    glBegin(GL_QUADS)
    glVertex3f(0, grid_sixe, 0)
    glVertex3f(grid_sixe, grid_sixe, 0)
    glVertex3f(grid_sixe, grid_sixe, bound_h)
    glVertex3f(0, grid_sixe, bound_h)
    glEnd()

    glColor3f(0.59, 1.0, 0.0)
    glBegin(GL_QUADS)
    glVertex3f(0, 0, 0)
    glVertex3f(0, grid_sixe, 0)
    glVertex3f(0, grid_sixe, bound_h)
    glVertex3f(0, 0, bound_h)
    glEnd()

    glColor3f(0, 1.0, 1.0)
    glBegin(GL_QUADS)
    glVertex3f(grid_sixe, 0, 0)
    glVertex3f(grid_sixe, grid_sixe, 0)
    glVertex3f(grid_sixe, grid_sixe, bound_h)
    glVertex3f(grid_sixe, 0, bound_h)
    glEnd()

 
    draw_character()
    draw_enemies()

    for ammo in active_bullets:
        glPushMatrix()
        glTranslatef(ammo.x, ammo.y, ammo.z)  
        glColor3f(1, 1, 0.213)  
        glutSolidCube(10)  # Bullet size
        glPopMatrix()

    
    draw_text(10, 770, f"Score: {current_score}")
    draw_text(10, 740, f"Missed Bullets: {missed_bullet_count}")
    draw_text(10, 710, f"Player Life: {player_health}")

    if game_over_flag:
        draw_text(400, 400, "GAME OVER! Press R to restart")
    
   
    glutSwapBuffers()


def keyboardListener(key, x, y):
    global player_obostan, player_orientation, player_health, game_over_flag, active_bullets, enemy_obostan, current_score, missed_bullet_count, cheat_mode_chalu, auto_follow_korbe

    newX, newY = player_obostan[0], player_obostan[1]

    angle_in_radians = math.radians(player_orientation)

    dx = math.cos(angle_in_radians) * 15
    dy = math.sin(angle_in_radians) * 15

    if key == b'w':
        newX += dx
        newY += dy
    elif key == b's':
        newX -= dx
        newY -= dy
    elif key == b'a':
        player_orientation = (player_orientation + 10) % 360
    elif key == b'd':
        player_orientation = (player_orientation - 10) % 360
    elif key == b'r':
        if game_over_flag:
            player_health = 5
            current_score = 0
            missed_bullet_count = 0
            game_over_flag = False
            active_bullets.clear()
            enemy_obostan[:] = [generate_random_enemy() for _ in range(5)]
            print("Game restarted!")
    elif key == b'c':
        cheat_mode_chalu = not cheat_mode_chalu
        print(f"Cheat mode {'enabled' if cheat_mode_chalu else 'disabled'}")
    elif key == b'v':
        if cheat_mode_chalu:
            auto_follow_korbe = not auto_follow_korbe

    if 0 <= newX <= 1100 and 0 <= newY <= 1100:
        player_obostan[0], player_obostan[1] = newX, newY

def specialKeyListener(key, x, y):
    global camera_pos
    x, y, z = camera_pos

    if key == GLUT_KEY_UP:
        z += 6
    elif key == GLUT_KEY_DOWN:
        z -= 6
    elif key == GLUT_KEY_LEFT:
        y += 6
    elif key == GLUT_KEY_RIGHT:
        y -= 6

    camera_pos = (x, y, z)

def mouseListener(button, state, x, y):
    global first_person_view, active_bullets

    if button == GLUT_LEFT_BUTTON and state == GLUT_DOWN:
        
        px, py, pz = player_obostan
        active_bullets.append(Bullet(px, py, pz, player_orientation))
        print(f"Bullet fired ")

    elif button == GLUT_RIGHT_BUTTON and state == GLUT_DOWN:
        first_person_view = not first_person_view 
        

def idle():
    global active_bullets, enemy_obostan, player_obostan, player_health, game_over_flag, current_score, missed_bullet_count, cheat_mode_chalu, auto_follow_korbe, last_fired_time, player_orientation, current_time

    if game_over_flag:
        return

    current_time += 1

    for bullet in active_bullets[:]:
        bullet.notun_obstan()

        if bullet.x < 0 or bullet.x > 1100 or bullet.y < 0 or bullet.y > 1100:
            active_bullets.remove(bullet)
            missed_bullet_count += 1
            print(f"Bullet missed! Total missed bullets: {missed_bullet_count}")
            if missed_bullet_count >= 10:
                game_over_flag = True
                print("Game Over! Too many missed bullets.")
            continue

        # Collision detection
        for enemy in enemy_obostan[:]:
            if is_collision(bullet, enemy):
                enemy_obostan.remove(enemy)
                active_bullets.remove(bullet)
                current_score += 1
                print(f"Enemy hit! Current score: {current_score}")
                
               
                enemy_obostan.append(generate_random_enemy())
                break

    updated_enemies = []
    for enemy in enemy_obostan[:]:
        x, y, scale, up = enemy

        dx = player_obostan[0] - x
        dy = player_obostan[1] - y
        dist = math.hypot(dx, dy)

        if dist > 0:
            x += 0.01 * dx / dist  
            y += 0.01 * dy / dist 

        if dist < 90:
            player_health -= 1
            print(f"Player hit by enemy! Life remaining: {player_health}")

            if player_health <= 0:
                game_over_flag = True
                print("Game Over! Player life reached zero.")

            continue

        if up:
            scale += 0.02
            if scale > 1.5:
                up = False
        else:
            scale -= 0.02
            if scale < 1.0:
                up = True

        updated_enemies.append([x, y, scale, up])

    while len(updated_enemies) < 5:
        newX = random.randint(50, 1050)
        newY = random.randint(50, 1050)
        updated_enemies.append([newX, newY, 1.0, True])

    enemy_obostan[:] = updated_enemies

    # Cheat mode 
    if cheat_mode_chalu:
        player_orientation = (player_orientation + 2) % 360  
        for enemy in enemy_obostan:
            dx = enemy[0] - player_obostan[0]
            dy = enemy[1] - player_obostan[1]
            Aim_angle = math.degrees(math.atan2(dy, dx)) % 360

            
            if abs((Aim_angle - player_orientation + 360) % 360) < 5:
                if current_time - last_fired_time >= 5:  
                    active_bullets.append(Bullet(player_obostan[0], player_obostan[1], 30, player_orientation))
                    last_fired_time = current_time
                   
                break

    if cheat_mode_chalu and auto_follow_korbe and first_person_view:
        px, py, pz = player_obostan
        head_h = 90
        fwd_off = 20
        

        angle_in_radians = math.radians(player_orientation)
        camX = px + math.cos(angle_in_radians) * fwd_off
        camY = py + math.sin(angle_in_radians) * fwd_off
        camZ = pz + head_h

       

        camera_pos = (camX, camY, camZ)
      

    glutPostRedisplay()

# Main function to set up OpenGL window and loop
def main():
    glutInit()
    glutInitDisplayMode(GLUT_DOUBLE | GLUT_RGB | GLUT_DEPTH)
    glutInitWindowSize(1000, 800)
    glutInitWindowPosition(100, 100)
    
    glutCreateWindow(b"LAB03")

    glClearColor(0.0, 0.0, 0.0, 1.0)

    glutDisplayFunc(showScreen)
    glutKeyboardFunc(keyboardListener)
    glutSpecialFunc(specialKeyListener)
    glutMouseFunc(mouseListener)
    glutIdleFunc(idle)

    glutMainLoop()

if __name__ == "__main__":
    main()