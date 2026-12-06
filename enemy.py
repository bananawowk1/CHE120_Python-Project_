import math
import random
import pygame

pygame.init() 

screen_length = 640
screen_width = 480

screen = pygame.display.set_mode((screen_length,screen_width))
clock = pygame.time.Clock()

running = True


class Bullet: 
    def __init__(self,x,y,vx,vy,color='red',radius=5):
        """
        Initializes all variables used within the Bullet Class:
        >> coords of the bullets (x,y) 
        >> the respective velocities (vx,vy)
        >> color of the bullet
        >> radius of the bullet (pixels)
        """
        self.x , self.y = x , y
        self.vx, self.vy = vx, vy
        self.color = color
        self.radius = radius

        
        

    def update(self, dt):
        self.x += self.vx * dt
        self.y += self.vy * dt

    def draw(self, screen):
        pygame.draw.circle(screen,self.color, (int(self.x), int(self.y)), self.radius)

    def hits(self,player_hitbox):
        closest_x = max(player_hitbox.left, min(self.x, player_hitbox.right))
        closest_y = max(player_hitbox.top, min(self.y, player_hitbox.bottom))

        dx = self.x - closest_x
        dy = self.y - closest_y
        return dx * dx + dy * dy <= self.radius * self.radius

class Electron:
    def __init__(self,x,y):
        self.x = x  
        self.y = y
        self.radius = 9
        self.collected = False  #This is what remembers if a player collected it

        #Small rectangle around electron for collision checking
        self.hitbox = pygame.Rect(
            x - self.radius,
            y - self.radius,
            self.radius * 2,
            self.radius * 2
        )

        self.visible = False #Makes the electron hidden at the start
    
    def draw(self,screen): #Draws electrons that have NOT been collected
        if self.visible == True and self.collected == False: 
            pygame.draw.circle(
                screen,
                (100,255,150),
                (self.x,self.y),
                self.radius
            )



bullets = []        #The list of bullets that will appear as attacks create them
spawn_timer = 0
spawn_interval = 0.75
attack_timer = 0    #Tracks how long the attack has been running
attack_duration = 10    #How long the attack lasts for
attack_finished = False #Remembers if attack finished or not
attack_style = "lattice" 
lattice_created = False #Remembers if the attack has been used
gap_start = random.randint(0,16)    #Chooses the safe gap for the first wave


#Electron Configs
electron = Electron(320,100)
electrons_collected = 0
cation_charge = 2

#Player Configs
player_hitbox = pygame.Rect(310,230,20,20)
player_hp = 100    #Sets Player health
font = pygame.font.Font(None,30) #Displays the Health



#GAME LOOP
while running: 

    dt = clock.tick(60) / 1000          #Determines the speed of everything in the game depending on the number of frames

    attack_timer += dt      #Adds the frame's time to the timer

    #BULLET SPAWNER
    if attack_timer < attack_duration: #Only spawns bullet if the attack is active
        spawn_timer += dt

        if spawn_timer >= spawn_interval: #This checks if the spawn_timer is greater than the intervals
            spawn_timer = 0               #This resets the timer back to 0 so that the spawn_timer again increases back to 0.75 from the number of frames

            if attack_style == "rain":
                bullet_x = random.randint(10,screen_length - 10) #Picks a random horizontal position on the screen.
                new_bullet = Bullet(bullet_x, 0 , 0, 280, color = "red") #This creates a bullet at the top, moving downwards.
            
            
            elif attack_style == "sweep":
                bullet_y = random.randint(10,screen_width-10)
                new_bullet = Bullet(0,bullet_y,280, 0, color="blue")
            
            
            elif attack_style == "aimed":
                start_x = screen_length // 2 #Start the bullet at the middle horizontally
                start_y = 0 #Places bulllet at the top of the screen

                dx = player_hitbox.centerx - start_x
                dy = player_hitbox.centery - start_y
                distance = math.hypot(dx,dy)

                bullet_vx = dx / distance * 280
                bullet_vy = dy / distance * 280

                new_bullet = Bullet (start_x, start_y, bullet_vx, bullet_vy, color = "yellow")
            
            
            
            elif attack_style == "lattice" and lattice_created == False:
                gap_center_x = 16 + gap_start * 32 + 48 #Find the horizontal center of that gap 

                electron.x = gap_center_x       #Place the electron above the gap
                electron.y = screen_width - 40  #Places it near the bottom of the arena
                electron.hitbox.center = (electron.x , electron.y) #Creates the collision area
                bullet_speed = 180 + electrons_collected * 60

                for bullet_number in range(20):
                    gap_is_here = (
                        bullet_number >= gap_start
                        and bullet_number < gap_start + 4
                    )
                
                    if gap_is_here == False:
                        bullet_x = bullet_number * 32 + 16
                        new_bullet = Bullet(bullet_x,0,0,bullet_speed, color = "orange") #Makes it fall downwards
                        bullets.append(new_bullet)
                    
                lattice_created = True

            # bullets.append(new_bullet) #The random bullet on the top of the screen will now fall down


    #CLEARING BULLETS
    if attack_timer >= attack_duration and attack_finished == False:
        
        bullets.clear()
        
        if attack_style == "rain":  #If phase just ended it will then switch to next phase
            attack_style = "sweep"
            attack_timer = 0
            spawn_timer = 0 
            print ("Sweep Attack Starting")

        elif attack_style == "sweep": 
            attack_style = "aimed"
            attack_timer = 0 
            spawn_timer = 0 
            print ("Aimed attack Starting")
        else: 
            attack_finished = True

            print ("Attack Finished")
    

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    keys = pygame.key.get_pressed()
    if keys[pygame.K_LEFT]:
        player_hitbox.x -= 4
    if keys[pygame.K_RIGHT]:
        player_hitbox.x += 4 
    if keys[pygame.K_UP]:
        player_hitbox.y -= 4
    if keys[pygame.K_DOWN]:
        player_hitbox.y += 4

    player_hitbox.clamp_ip(screen.get_rect())   #This will ensure that the hitbox remains within the game window.

    screen.fill((0,0,0))

    if attack_style == "lattice" and lattice_created == False:
        gap_left = 16 + gap_start * 32  #Finds the left edge of the safe spot
        gap_rectangle = pygame.Rect(gap_left, 0, 4*32, screen_width)    #Makes this space 4 bullets wide
        pygame.draw.rect(screen, (100,255,150), gap_rectangle, 2)

    for bullet in bullets:               #This goes through every bullet that is on screen
        bullet.update(dt)                #This is what moves the bullet itself through the move function within the Bullet Class
    
    #BULLET COLLISION CODE
    hit_bullets = []                     #This is responsible for making a list of bullets that collide with the player hitbox.

    for bullet in bullets: 
        if bullet.hits(player_hitbox):
            hit_bullets.append(bullet)   #This adds the bullet that hits the player into the hitbullet list
    
    
    if len(hit_bullets) > 0:             #Checks if there was any collision by seeing if the hit bullet list is greater than 0
        damage = 10 * len(hit_bullets)         #For any collision this is what happens
        player_hp = player_hp - damage

        if player_hp < 0:
            player_hp = 0
        
        print("Player got hit, HP: " , player_hp)

    #ELECTRON COLLECTION CHECK
    if electron.visible == True and electron.collected == False:
        if player_hitbox.colliderect(electron.hitbox):
            electron.collected = True   
            electrons_collected += 1
            cation_charge -= 1      #Reduces charge

            if cation_charge == 1:
                print ("collected electron became M+")
                lattice_created = False #Allows another lattice to be created
                spawn_timer = 0 #Restarts all timers
                attack_timer = 0
                attack_finished = False     #Lets next attack run
                gap_start = random.randint(0,16)
                electron = Electron (320,100)   #Makes a new electron

            elif cation_charge == 0:
                print ("Became neutral")
                attack_finished = True
            print ("Electron collected: ", electrons_collected)
        
    

    #CLEARING BULLETS CODE
    remaining_bullets = []

    for bullet in bullets:
        if bullet not in hit_bullets:   #This ignores any bullet that hits the player
            bullet_on_screen = (        #Creates a condition list to see if the bullet is within the bounds of the screen
                bullet.x >= -bullet.radius  #This checks to see if the entire bullet is on screen or off screen
                and bullet.x <= screen_length + bullet.radius
                and bullet.y >= -bullet.radius
                and bullet.y <= screen_width + bullet.radius
            )

            if bullet_on_screen == True:
                remaining_bullets.append(bullet)    #Any bullet that is still on screen is appended to the remaining bullet list
    
    bullets = remaining_bullets

    if lattice_created == True and len(bullets) == 0:
        electron.visible = True
        
    for bullet in bullets:
        bullet.draw(screen)
    
    pygame.draw.rect(screen, (255,255,255), player_hitbox, 2)
    health_text = font.render("Player HP: " + str(player_hp), True, (255,255,255)) #Makes the healthbar a text
    screen.blit(health_text, (10,10)) #Draws the hatlh bar in the top left corner
    
    if cation_charge == 2:
        charge_label = "Cation Charge: +2"
    elif cation_charge == 1:
        charge_label = "Cation Charge: +1"
    else:
        charge_label = "Neutral Atom"
    
    #Turns the label into a text and draws it below the health text
    charge_text = font.render(charge_label, True, (100,255,150))
    screen.blit(charge_text, (10,40))
    electron.draw(screen)   #Draws electrons that have not been collected
    pygame.display.flip()

pygame.quit()
