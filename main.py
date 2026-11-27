from pygame import *
init()
main_win=display.set_mode((1000,700))
bg=transform.scale(image.load('tennis_cort.png'),(1000,700))
game=True
clock=time.Clock()




class Game_sprite(sprite.Sprite):
    def __init__(self,img,x,y,w,h):
        super().__init__()
        self.image=transform.scale(image.load(img),(w,h))
        self.rect=self.image.get_rect()
        self.rect.x=x
        self.rect.y=y
        self.w=w
        self.h=h
        self.timer=0
    def recive(self):
        main_win.blit(self.image,(self.rect.x,self.rect.y))
        

class Game_Fstplay(Game_sprite):
    def rocketPlay(self):
        keys=key.get_pressed()
        if keys[K_UP] and self.rect.y>0:
            self.rect.y-=10
        if keys[K_DOWN] and self.rect.y<700:
            self.rect.y+=10

class Game_Sndplay(Game_sprite):
    def rocketPlay(self):
        keys=key.get_pressed()
        if keys[K_w] and self.rect.y>0:
            self.rect.y-=10
        if keys[K_s] and self.rect.y<700:
            self.rect.y+=10




rocket1=Game_sprite('racket.png',0,320,25,150)
rocket2=Game_sprite('racket.png',974,320,25,150)





while game:
    for  i in event.get():
        if i.type==QUIT:
            game=False
    main_win.blit(bg,(0,0))
    rocket1.recive()
    rocket2.recive()









    
      
    display.update()
    clock.tick()