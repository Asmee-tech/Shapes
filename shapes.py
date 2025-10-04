import pygame
pygame.init()
screen=pygame.display.set_mode((500,500))

TITLE="Shapes!"
class shape():
    def __init__(self,color,pos,radius):
        self.surf=screen
        self.radius=radius
        self.color=color
        self.pos=pos
    def draw(self):
        self.draw_circle=pygame.draw.circle(self.surf,self.color,self.pos,self.radius)

circ1=shape("pink",(30,40),20)
circ2=shape("yellow",(250,250),100)
run=True
while run:
    for event in pygame.event.get():
        if event.type==pygame.QUIT:
            run=False
            
    circ1.draw()
    circ2.draw()
    
    pygame.display.update()
pygame.quit()   