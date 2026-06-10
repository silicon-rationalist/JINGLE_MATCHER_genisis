import pygame,random

class mainpg:
    def __init__(self,jm):
        pygame.init()
        self.tim=0
        self.screen=jm.screen
        self.screen_rect=self.screen.get_rect()
        self.font_size=50
        self.font=jm.pname_font
        self.font1=jm.font1
        self.pname=jm.pname_inp
        self.spcin=jm.spcin
        self.players=jm.participant_list
        self.orangenamecard=pygame.image.load('resources/orngnamecard.png')
        self.greennamecard=pygame.image.load('resources/greennamecard.png')
        self.bluenamecard=pygame.image.load('resources/bluenamecard.png')
        self.name_card=[self.orangenamecard,self.greennamecard,self.bluenamecard]
        self.name_colors=[(254,76,2),(35,186,45),(33,113,211)]
        self.ninpimg=pygame.image.load('resources/ninp.png')
        self.coninp=self.ninpimg.get_rect()
        self.text_img=pygame.image.load('resources/tc.png')
        self.cb_t=pygame.image.load('resources/close_button.png')
        self.cb_f=pygame.image.load('resources/close_buttonF.png')
        self.entimg_false=pygame.image.load('resources/enter_buttonf.png')
        self.entimg=pygame.image.load('resources/enter_button.png')
        self.exit_f_img=pygame.image.load('resources/exit_false.png')
        self.addbut_img=pygame.image.load('resources/addbut.png')
        self.editbut_img=pygame.image.load('resources/editbut.png')
        self.shufflebut_img=pygame.image.load('resources/shufflebut.png')
        self.delpop_img=pygame.image.load('resources/p_del.png')
        self.done_but_img=pygame.image.load('resources/done_but.png')

    def player_card(self,y):
        x=15
        a=0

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

    def delpop(self,y):
        x=[215,460,695]
        a=0
        for i in self.players:
            self.screen.blit(self.delpop_img,(x[a],y))
            a+=1
            if a==3:
                a=0
                y+=70
    
    def delpop_clicked(self,y,tup:tuple):
        z=[range(215,235),range(460,480),range(695,715)]
        n=0
        a=0
        for i in self.players:
            if tup[1] in range(y,y+20):
                if tup[0] in z[a]:
                    self.players.pop(n)
                    return True
            n+=1
            a+=1
            if a==3:
                a=0
                y+=70
            
    def done_but(self):
        self.screen.blit(self.done_but_img,(580,600))

    def done_butclicked(self,tup:tuple):
        if tup[0] in range(580,670) and tup[1] in range(600,680):
            return True
    
    def player_input(self):
        self.screen.blit(self.ninpimg,(175,20))
    
    def blink(self,x=215):
        if self.spcin>540:
            self.spcin=540
        if self.tim<301:
            self.screen.blit(self.text_img,(self.spcin,95))
            self.tim+=1
        elif self.tim==361:
            self.tim=0
        else:
            self.tim+=1

    def text_inp(self,name):
        pname=self.font.render(name,True,(0,19,30))
        self.spcin=pname.get_rect()[2]+211
        self.screen.blit(pname,((210,95)))
    
    def close_button(self,state:bool=True):
        if state:
            self.screen.blit(self.cb_t,(570,30))
        else:
            self.screen.blit(self.cb_f,(570,30))

    def closebuttonclicked(self,tup:tuple):
        if tup[0] in range(570,630) and tup[1] in range(30,80):
            return True
    
    def enter_button(self,state:bool=True):
        if state:
            self.screen.blit(self.entimg,(570,95))
        else:
            self.screen.blit(self.entimg_false,(570,95))

    def enterbuttonclicked(self,tup:tuple):
        if tup[0] in range(570,630) and tup[1] in range(95,155):
            return True

    def check_events_till(self):
        if self.spcin+18>540:
            return False
        return True
    
    def addbut(self):
        self.screen.blit(self.addbut_img,(215,640))
    
    def addbutclicked(self,tup:tuple):
        if tup[0] in range(230,285) and tup[1] in range(655,710):
            return True

    def shufflebut(self):
        self.screen.blit(self.shufflebut_img,(160,600))

    def shufflebutclicked(self,tup:tuple):
        if tup[0] in range(330,395) and tup[1] in range(630,710):
            return True
    
    def editbut(self):
        self.screen.blit(self.editbut_img,(410,638))

    def editbutclicked(self,tup:tuple):
        if tup[0] in range(425,480) and tup[1] in range(653,708):
            return True
    
    def secsanta(self,participant:list):
        participants=participant.copy()
        rlist=[]
        for i in range(len(participants)-1):
            gift=participant[i]
            an=random.choice(participants)
            while an==gift:
                an=random.choice(participants)
            participants.remove(an)
            rlist.append(an)
        rlist.append(participants[-1])
        if participant[-1]==rlist[-1]:
            rlist[-1],rlist[-2]=rlist[-2],rlist[-1]
            
        return dict(zip(participant,rlist))