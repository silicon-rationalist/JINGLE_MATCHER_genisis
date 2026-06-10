import pygame,json,sys

class matchpage:
    def __init__(self,jm):
        pygame.init()
        self.screen=jm.screen
        self.screen_rect=self.screen.get_rect()
        self.font1=jm.font1
        self.font=jm.pname_font
        self.font2=pygame.font.Font('resources/bd.ttf',40)
        self.players=jm.participant_list
        self.name_colors=[(254,76,2),(35,186,45),(33,113,211)]
        self.orangenamecard=pygame.image.load('resources/orngnamecard.png')
        self.greennamecard=pygame.image.load('resources/greennamecard.png')
        self.bluenamecard=pygame.image.load('resources/bluenamecard.png')
        self.name_card=[self.orangenamecard,self.greennamecard,self.bluenamecard]
        self.ctr=pygame.image.load('resources/ctr.png')
        self.puf1=pygame.image.load('resources/puf1.png')
        self.puf2=pygame.image.load('resources/puf2.png')
        self.puf3=pygame.image.load('resources/puf3.png')
        self.puf4=pygame.image.load('resources/puf4.png')
        self.puf5=pygame.image.load('resources/puf5.png')
        self.syn=pygame.image.load('resources/syn.png')
        self.nextplayer=pygame.image.load('resources/nextplayer.png')
        self.fmsg=pygame.image.load('resources/fmsg.png')
        self.exit=pygame.image.load('resources/exit.png')
        with open('p_r.json','r') as f:
            self.p_r=json.load(f)
        self.giftto=''
        self.a_start=jm.name_reveal_start
        self.tim=0

    def player_card(self,y,bol:bool,tup):
        if not bol:
            x=15
            a=0
            if len(self.players):
                for i in self.players:
                    name=self.font1.render(i,True,self.name_colors[a])
                    self.screen.blit(self.name_card[a],(x,y))
                    self.screen.blit(name,(x+50,y+20))
                    x+=240
                    a+=1
                    if a==3:
                        a=0
                        y+=70
                        x=15
        
                self.screen.blit(self.syn,(0,-18))
            
            else:
                self.screen.blit(self.fmsg,(100,30))
                self.screen.blit(self.exit,(220,550))
                if tup[0] in range(220,460) and tup[1] in range(550,627):
                    sys.exit()

                    
    def player_clicked(self,y,tup:tuple):
        ran=[range(15,235),range(255,475),range(500,715)]
        a=0
        b=len(self.players)
        if b:
            for i in range(b):
                if tup[1] in range(y+30,y+80):     
                    if tup[0] in ran[a]:
                        self.giftto=self.p_r[self.players[i]]
                        self.players.pop(i)
                        return True
                
                a+=1
                if a==3:
                    a=0
                    y+=70

    def wtoclick(self):
        self.screen.blit(self.ctr,(10,0))
        self.screen.blit(self.puf1,(130,170))

    def check_click(self,tup:tuple):
        if tup[0] in range(190,500) and tup[1] in range(150,520):
            return True
        
    def name_reveal_ani(self):
        self.tim+=1
        if self.tim<61:
            self.screen.blit(self.puf1,(130,170))
        elif self.tim<121:
            self.screen.blit(self.puf2,(130,170))
        elif self.tim<181:
            self.screen.blit(self.puf3,(100,238))
        elif self.tim<241:
            self.screen.blit(self.puf4,(100,238))
        else:
            self.screen.blit(self.puf5,(125,238))
            name=self.font2.render(self.giftto.upper(),True,(0,0,0))
            ax=(230-name.get_rect()[2])/2
            self.screen.blit(name,(230+ax,355))
            self.screen.blit(self.nextplayer,(230,630))

    def r_name_reveal_ani(self):
        self.tim+=1
        if self.tim<31:
            self.screen.blit(self.puf4,(100,238))
        elif self.tim>30 and self.tim<61:
            self.screen.blit(self.puf3,(100,238))
        elif self.tim>60 and self.tim<91:
            self.screen.blit(self.puf2,(130,170))
        elif self.tim>90 and self.tim<121:
            self.screen.blit(self.puf1,(130,170))
        elif self.tim==121:
            return True
        return False
    
    def nextplayerclicked(self,tup:tuple):
        self.tim=0
        if tup[0] in range(230,470) and tup[1] in range(630,705):
            self.tim=0
            return True


        
        
    
    

    

