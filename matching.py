import pygame
pygame.init()

WIDTH= 800
HEIGHT=800

screen= pygame.display.set_mode((WIDTH,HEIGHT))
image= pygame.image.load("candy crush.jpg")
screen.fill("white")



while True:
    
    for event in pygame.event.get():
        if event.type== pygame.QUIT:
            pygame.quit()
        font= pygame.font.SysFont("Arial",40)
        text= font.render("Ludo",True,(0,0,0))
        screen.blit(image,(150,150))
        screen.blit(text,(400,175))

        image2= pygame.image.load("ludo.png")
        font2= pygame.font.SysFont("Arial",40)
        text2= font2.render("Temple Run",True,(0,0,0))
        screen.blit(image2,(150,250))
        screen.blit(text2,(400,275))

        image3= pygame.image.load("temple run.png")
        font3= pygame.font.SysFont("Arial",40)
        text3= font3.render("Subway Surfers",True,(0,0,0))
        screen.blit(image3,(150,350))
        screen.blit(text3,(400,375))

        image4= pygame.image.load("subway surfers.png")
        font4= pygame.font.SysFont("Arial",40)
        text4= font4.render("Candy Crush",True,(0,0,0))
        screen.blit(image4,(150,450))
        screen.blit(text4,(400,475))

        if event.type== pygame.MOUSEBUTTONDOWN:
            pos= pygame.mouse.get_pos()
            pygame.draw.circle(screen,"black",(pos),10,0) 
            pygame.display.update()
        elif event.type== pygame.MOUSEBUTTONUP:
            posit=pygame.mouse.get_pos()
            pygame.draw.line(screen,"black",(pos),(posit),4)
            pygame.draw.circle(screen,"black",(posit),10,0) 

    pygame.display.update()
