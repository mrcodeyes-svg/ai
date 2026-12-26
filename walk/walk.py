import pygame
import random

#start pygame with a 800x800 screen
pygame.init()
screen = pygame.display.set_mode((800, 800))
#make the window name ai
pygame.display.set_caption("ai")
#make the clock
clock = pygame.time.Clock()
# Player setup (x, y, width, height)
fps = 180#the fps the game runs at
apple = pygame.FRect(random.randint(0, screen.width- 30), random.randint(0, screen.height - 30), 30, 30) #the apple
player = pygame.FRect(375, 275, 30, 30) #the player or ai
best_ai = [] #the best ai
best_score = 0 #the best score for an ai
ai = [] #the curnet ai
score = 0 #the score of the curnet ai
best_path = [] #the best path that the ai can take
speed = 300 / fps #the speed of the ai
new_ai = False #check if there is a new ai
main_score = 0 #the score for how many apples there are

#use this to find the best path to get there
def find_path():
    global best_path, running #make sure everyone else can use these and make sure this function can mod them
    best_path = []
    path_found = False
    while not path_found: #while we have not found the path we keep going
        clock.tick(fps)#tick the clock

        for event in pygame.event.get():#if we get quit then clean everything
            if event.type == pygame.QUIT:
                running = False
                path_found = True
        #the thing that leads the ai
        if player.x > apple.x:
            outputx = 0
        elif player.x < apple.x:
            outputx = 1
        if player.y > apple.y:
            outputy = 0
        elif player.y < apple.y:
            outputy = 1
        #append to bestpath
        best_path.append(outputx)
        best_path.append(outputy)
        
        #left
        if outputx == 0:
            player.x -= speed
        #right
        if outputx == 1:
            player.x += speed
        #up
        if outputy == 0:
            player.y -= speed
        #down
        if outputy == 1:
            player.y += speed 
        #if we colliding with the apple then end it
        if player.colliderect(apple):
            player.x = 375
            player.y = 275
            path_found = True

        #draw
        screen.fill((30, 30, 30))
        pygame.draw.rect(screen, (0, 200, 255), player)
        pygame.draw.rect(screen, (255, 0, 0), apple)
        pygame.display.flip()

#set running to true and find the best path
running = True
find_path()

#what we do when we win
def reset():
    global best_path, ai, best_ai, best_score
    best_score = 0
    ai = []
    for _ in range(len(best_path)):
        ai.append(0)
    best_ai = ai.copy()

reset()
#start the main thing
while running:
    #for everything thing in best path we do all this
    for step in range(0, len(best_path), 2):
        clock.tick(fps)#fps, makes the game run
        
        #quit and clean up
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
        #if we are bigger than best_score we start modding
        if step >= best_score:
            outputx = random.randint(0,1)
            ai[step] = outputx
        if step + 1 >= best_score:
            outputy = random.randint(0,1)
            ai[step+1] = outputy
        
        #left
        if 0 == ai[step]:
            player.x -= speed
        #right
        if 1 == ai[step]:
            player.x += speed
        #up
        if 0 == ai[step + 1]:
            player.y -= speed
        #down
        if 1 == ai[step + 1]:
            player.y += speed

        #see if we are colliding with the apple
        if player.colliderect(apple):
            apple.x = random.randint(0, round(screen.width - apple.width))#make the apple pos random
            apple.y = random.randint(0, round(screen.height - apple.height))#same here
            player.x = 375#send the player back to spawn
            player.y = 275
            find_path() #find the best path to the apple
            reset()#reset
            score = 0#make scpre 0
            new_ai = True#set new ai to true
            main_score += 1#chnage the amount of apples we have got by 1
            print("score: " + score)#print
            break#break out the loop

        #draw
        screen.fill((30, 30, 30))
        pygame.draw.rect(screen, (0, 200, 255), player)
        pygame.draw.rect(screen, (255, 0, 0), apple)
        pygame.display.flip()

    #set the score to 0
    score = 0
    #check if its not a new ai
    if not new_ai:
        #we go through best path and give it a score
        for i in range(len(best_path)):
            if ai[i] == best_path[i]:
                score += 1
            #when it fails it goes back to spawn
            else:
                player.x = 375
                player.y = 275
                break#break the for loop
        #if the score is better than the best score than we change it over
        if score > best_score:
            best_score = score
            best_ai = ai.copy()#copy so we dont mod best ai when changing ai
        ai = best_ai.copy()#do the same here
    new_ai = False#make sure we know its not a new ai
    
#stop the game
pygame.quit()