from pygame import *
init()
font.init()
main_win=display.set_mode((1000,700))
bg=transform.scale(image.load('tennis_cort.png'),(1000,700))
game=True
clock=time.Clock()
font1=font.Font(None,70)
win1=font1.render('Выиграл первый игрок',True,(0,255,0))
win2=font1.render('Выиграл второй игрок',True,(0,255,0))


class Game_sprite(sprite.Sprite):
    def __init__(self,img,speed,x,y,w,h):
        super().__init__()
        self.image=transform.scale(image.load(img),(w,h))
        self.rect=self.image.get_rect()
        self.speed=speed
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
            self.rect.y-=self.speed
        if keys[K_DOWN] and self.rect.y<550:
            self.rect.y+=self.speed

class Game_Sndplay(Game_sprite):
    def rocketPlay(self):
        keys=key.get_pressed()
        if keys[K_w] and self.rect.y>0:
            self.rect.y-=self.speed
        if keys[K_s] and self.rect.y<550:
            self.rect.y+=self.speed

class Game_Ballplay(Game_sprite):
    def __init__(self,img,speed,x,y,w,h):
        super().__init__(img,speed,x,y,w,h)
        self.speed_x=speed
        self.speed_y=speed
    def ballPlay(self):
        self.rect.x+=self.speed_x
        self.rect.y+=self.speed_y
        if self.rect.y>=650 or self.rect.y<0:
            self.speed_y*=-1
        if sprite.collide_rect(self,rocket1) or sprite.collide_rect(self,rocket2):
            self.speed_x*=-1

        




rocket1=Game_Fstplay('racket.png',6,0,320,25,150)
rocket2=Game_Sndplay('racket.png',6,974,320,25,150)
ball=Game_Ballplay('tenis_ball.png',5,490,340,50,50)
finish=False



while game:
    for  i in event.get():
        if i.type==QUIT:
            game=False
    if  not finish:
        main_win.blit(bg,(0,0))
        rocket1.recive()
        rocket2.recive()
        ball.recive()
        rocket1.rocketPlay()
        rocket2.rocketPlay()
        ball.ballPlay()
        if ball.rect.x<=0:
            main_win.blit(win2,(400,300))
            finish=True
        if ball.rect.x>=950:
            main_win.blit(win1,(400,300))
            finish=True








    
      
    display.update()
    clock.tick(60)