import pygame as pg
import sys
import settings
from homepage import homepage
from mainpage import mainpg
from matchingpage import matchpage
import json 

class jingle_matcher:
    def __init__(self):
        pg.init()
        self.settings=settings.Settings()
        self.screen=pg.display.set_mode((self.settings.screenwidth,self.settings.screenheight))
        self.icon=pg.image.load("resources/jml64.png")
        self.cap=pg.display.set_caption("Jingle Matcher")
        self.set_icon=pg.display.set_icon(self.icon)
        self.options=True
        self.hp=True
        self.mp=False
        self.spcin=215
        self.pname_inp=''
        self.modbuttons=True
        self.delpops=False
        self.pname_font=pg.font.Font('resources/ac.ttf',50)
        self.font1=pg.font.Font('resources/Jersey ~M54.ttf',17)
        self.participant_list=[]
        self.yofnamecard=20
        self.match_pg=False
        self.name_reveal=False
        self.name_reveal_start=False
        self.r_ani=False
        self.homepage=homepage(self)
        self.mainpg=mainpg(self)
        

    def rungame(self):
        while True:
            self.check_events()
            self.update_screen()

    def check_events(self):
        self.check_len=bool(len(self.pname_inp))
        self.check_lenlist=len(self.participant_list)>=2
        
        if self.hp:
            self.homepage.mouseinplaybutton(pg.mouse.get_pos())
    
        for event in pg.event.get():
            if event.type==pg.QUIT:
                sys.exit()   
                                               
            elif event.type==pg.KEYDOWN:
               if self.mp:
                if self.mainpg.check_events_till():
                    if str(event.unicode).upper() in 'ABCDEFGHIJKLMNOPQRSTUVWXYZ':
                        self.pname_inp+=event.unicode
                    elif event.key==pg.K_SPACE:
                        self.pname_inp+=' '
                    elif event.key==pg.K_BACKSPACE:
                        self.pname_inp=self.pname_inp[:-1]
                    elif event.key==pg.K_RETURN:
                        if self.check_len:
                            if not(self.pname_inp in self.participant_list):
                                self.participant_list.append(self.pname_inp)
                                self.pname_inp=''
                    elif event.key==pg.K_BACKSPACE:
                        self.pname_inp=self.pname_inp[:-1]
                else:
                    if event.key==pg.K_BACKSPACE:
                        self.pname_inp=self.pname_inp[:-1]
                    elif event.key==pg.K_RETURN:
                        self.participant_list.append(self.pname_inp)
                        self.pname_inp=''

            elif event.type==pg.MOUSEBUTTONUP:
                if self.hp:
                    if self.homepage.playbuttonclicked(pg.mouse.get_pos()):
                        self.hp=False
                        self.mp=True
                                                          
                if self.mp:
                    if self.mainpg.closebuttonclicked(pg.mouse.get_pos()):
                        if self.check_lenlist:
                            self.options=False
                            self.modbuttons=True
                    

                    if self.mainpg.enterbuttonclicked(pg.mouse.get_pos()):
                        if self.check_len:
                            if not(self.pname_inp in self.participant_list):
                                self.participant_list.append(self.pname_inp)
                                self.pname_inp=''

                    if self.mainpg.addbutclicked(pg.mouse.get_pos()):
                        self.options=True

                    if self.mainpg.editbutclicked(pg.mouse.get_pos()):
                        self.modbuttons=False
                        self.delpops=True
                        
                    if self.modbuttons==False:
                        self.mainpg.delpop_clicked(self.yofnamecard,pg.mouse.get_pos())

                    if self.mainpg.done_butclicked(pg.mouse.get_pos()):
                        self.delpops=False  
                        if self.check_lenlist:
                            self.modbuttons=True  
                        else:     
                            self.options=True

                    if self.mainpg.shufflebutclicked(pg.mouse.get_pos()):
                        self.mp=False
                        self.match_pg=True
                        self.yofnamecard=75
                        self.p_r=self.mainpg.secsanta(self.participant_list)
                        with open("p_r.json", "w") as plist:
                                json.dump(self.p_r,plist)
                        self.matpg=matchpage(self)
                if self.name_reveal:
                    if self.matpg.check_click(pg.mouse.get_pos()):
                        self.name_reveal_start=True
                
                if self.name_reveal_start:
                    if self.matpg.nextplayerclicked(pg.mouse.get_pos()):
                        self.name_reveal_start=0
                        self.r_ani=True
                         

            elif event.type==pg.MOUSEBUTTONDOWN:
                if self.match_pg:
                    if pg.mouse.get_pressed()[0]:
                        if self.matpg.player_clicked(self.yofnamecard,pg.mouse.get_pos()):
                            self.name_reveal=1
                        
            elif event.type==pg.MOUSEWHEEL:
                if self.mp:
                    if not self.options:
                        base=len(self.participant_list)>24
                        if base:
                            pran=self.yofnamecard<11
                            nran=-(((((len(self.participant_list)-1)//3)+1)*70)- 560)+40
                            if self.yofnamecard>nran and event.y==-1:
                                self.yofnamecard+=event.y*15
                            elif pran and event.y==1:
                                self.yofnamecard+=event.y*15
                elif self.match_pg:
                    if not self.name_reveal:
                        base=len(self.participant_list)>27
                        if base:
                            pran=self.yofnamecard<71
                            nran=-(((((len(self.participant_list)-1)//3)+1)*70)- 630)+40
                            if self.yofnamecard>nran and event.y==-1:
                                self.yofnamecard+=event.y*15
                            elif pran and event.y==1:
                                self.yofnamecard+=event.y*15

                    
              
    def update_screen(self):
        self.screen.fill(self.settings.bg_color)
        if self.hp:
            self.homepage.blitme()
            self.homepage.playbutton()
        if self.mp:
            if self.options:
                self.mainpg.player_card(165)
                self.mainpg.player_input()
                self.mainpg.blink(self.spcin)
                self.mainpg.text_inp(self.pname_inp)
                self.mainpg.close_button(self.check_lenlist)
                self.mainpg.enter_button(self.check_len)
            else:
                self.mainpg.player_card(self.yofnamecard)
                if self.modbuttons:
                    self.mainpg.shufflebut()
                    self.mainpg.addbut()
                    self.mainpg.editbut()
                elif self.delpops:
                    self.mainpg.delpop(self.yofnamecard)
                    self.mainpg.done_but()

        if self.match_pg:
            self.matpg.player_card(self.yofnamecard+30,self.name_reveal,pg.mouse.get_pos())
            if (not self.name_reveal_start and self.name_reveal) and not self.r_ani:
                self.matpg.wtoclick()
            elif self.name_reveal_start and not self.r_ani:
                self.matpg.name_reveal_ani()
            elif self.r_ani:
                if self.matpg.r_name_reveal_ani():
                    self.name_reveal=0
                    self.r_ani=False

        pg.display.flip() 

if __name__ =='__main__':
    jm=jingle_matcher()
    jm.rungame()