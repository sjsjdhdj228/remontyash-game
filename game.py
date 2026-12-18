import tkinter as tk, random, math, json
from pathlib import Path

W,H=1100,680
SAVE=Path.home()/".remontyash_save.json"
LEVELS=[
 ("ПОДЪЕЗД ЧАТА","Админская смена началась. Пробейся через охрану.",5),
 ("КОРИДОР МОДЕРАЦИИ","Каждый пост отправляют на проверку.",7),
 ("СЕРВЕРНАЯ","Сигнал ведёт глубже. Серверная под охраной.",8),
 ("АРЕНА ЛЁХ","Собери поддержку перед финальной встречей.",9),
 ("ЗАЛ ВИШНИ","Финальный раунд. Вишня вышел лично.",0)]
class Game:
 def __init__(self,r):
  self.r=r; r.title("РЕМОНТЯШ: ПОСЛЕДНИЙ АДМИН"); r.resizable(False,False)
  self.c=tk.Canvas(r,width=W,height=H,bg="#080d19",highlightthickness=0); self.c.pack()
  self.keys=set(); r.bind("<KeyPress>",self.down); r.bind("<KeyRelease>",self.up); r.protocol("WM_DELETE_WINDOW",self.close)
  try:self.best=json.loads(SAVE.read_text()).get("best",0)
  except:self.best=0
  self.state="menu"; self.frame=0; self.menu()
  self.tick()
 def close(self):
  try:SAVE.write_text(json.dumps({"best":self.best}))
  except:pass
  self.r.destroy()
 def down(self,e):
  k=e.keysym.lower(); self.keys.add(k)
  if self.state=="menu" and k in ("return","space"):self.start()
  elif self.state=="play":
   if k=="escape":self.state="pause"; self.draw_pause()
   if k in ("space","j") and self.cool<=0:self.attack()
   if k in ("e","k") and self.ally<=0:self.special()
  elif self.state=="pause" and k=="escape":self.state="play"
  elif self.state in ("won","lost") and k in ("return","space"):self.state="menu";self.menu()
 def up(self,e):self.keys.discard(e.keysym.lower())
 def txt(self,x,y,s,size=18,col="#eaf5ff",bold=False,anchor="center"):
  self.c.create_text(x,y,text=s,fill=col,font=("Segoe UI",size,"bold" if bold else "normal"),anchor=anchor)
 def bg(self,title=""):
  c=self.c;c.delete("all");c.create_rectangle(0,0,W,H,fill="#080d19",outline="")
  for x in range(0,W,70):
   h=100+(x*17)%170;c.create_rectangle(x,420-h,x+48,420,fill="#0d192b",outline="#152b43")
   for y in range(440-h,410,28):c.create_rectangle(x+9,y,x+15,y+8,fill="#1c3c58",outline="")
  c.create_rectangle(0,420,W,H,fill="#111c2c",outline="");c.create_line(0,565,W,565,fill="#243c55",width=2)
  for x in (70,260,850,1030):
   c.create_rectangle(x-28,150,x+28,415,fill="#0b1423",outline="#31516d",width=3)
   for y in range(180,395,43):
    c.create_rectangle(x-18,y,x+18,y+24,fill="#152c43",outline="#28516c");c.create_oval(x-10,y+9,x-4,y+15,fill="#63e7ff",outline="")
  if title:self.txt(W/2,38,title,14,"#6fe5ff",True)
 def menu(self):
  self.bg("РЕМОНТЯШ CHAT • ARCADE STORY");self.txt(550,155,"РЕМОНТЯШ",58,"#f4f8ff",True);self.txt(550,218,"ПОСЛЕДНИЙ АДМИН",27,"#62e5ff",True)
  self.txt(550,290,"ЧАТ ВЫХОДИТ ИЗ-ПОД КОНТРОЛЯ",17,"#9bb5ca")
  self.box(300,345,800,545);self.txt(550,380,"ENTER — НАЧАТЬ ИГРУ",21,"#fff",True)
  self.txt(550,425,"A/D или ←/→ — движение   W/S или ↑/↓ — глубина арены",13)
  self.txt(550,458,"ПРОБЕЛ/J — удар   E/K — поддержка Лёх",13);self.txt(550,495,f"РЕКОРД: {self.best}",14,"#ffc96b",True)
 def box(self,x,y,a,b):self.c.create_rectangle(x,y,a,b,fill="#101b2d",outline="#31516e",width=2)
 def start(self):
  self.level=0;self.score=0;self.lives=3;self.hp=100;self.x=130.;self.y=520.;self.face=1;self.cool=0;self.ally=0;self.inv=0;self.swing=0;self.load();self.state="play"
 def load(self):
  self.enemies=[];self.bullets=[];self.pickups=[]
  title,desc,n=LEVELS[self.level];self.dialogue=desc;self.dt=180
  if self.level<4:
   for i in range(n):self.enemies.append([470+(i%4)*145+random.randint(-25,25),490+random.randint(-65,55),35+self.level*4,35+self.level*4,1.0+self.level*.12])
   if self.level in (1,3):self.pickups.append([700,510])
   self.boss=None
  else:self.boss=[850.,500.,420,420,0]
 def attack(self):
  self.cool=23;self.swing=10;hit=False
  for e in self.enemies:
   if abs(e[0]-(self.x+self.face*60))<90 and abs(e[1]-self.y)<85:e[2]-=22;hit=True
  if self.boss and abs(self.boss[0]-(self.x+self.face*60))<115 and abs(self.boss[1]-self.y)<100:self.boss[2]-=18;hit=True
  if hit:self.score+=10
 def special(self):
  self.ally=300;self.dialogue="ЛЁХИ: «МЫ НА ПОДХВАТЕ!»";self.dt=100
  for e in self.enemies:e[2]-=20
  if self.boss:self.boss[2]-=50
  self.score+=25
 def person(self,x,y,color,scale=1,boss=False):
  c=self.c;s=scale;c.create_oval(x-22*s,y-110*s,x+22*s,y-66*s,fill="#e6b99b",outline="#f5d2bb",width=2)
  c.create_oval(x-24*s,y-114*s,x+24*s,y-104*s,fill="#25364d",outline="")
  c.create_rectangle(x-26*s,y-65*s,x+26*s,y-15*s,fill=color,outline="#d5e7f4",width=2)
  c.create_line(x-13*s,y-15*s,x-17*s,y+20*s,fill="#d5e7f4",width=8);c.create_line(x+13*s,y-15*s,x+17*s,y+20*s,fill="#d5e7f4",width=8)
  c.create_line(x-23*s,y-52*s,x-38*s,y-25*s,fill="#e6b99b",width=8);c.create_line(x+23*s,y-52*s,x+38*s,y-25*s,fill="#e6b99b",width=8)
  if boss:self.txt(x,y-135*s,"ВИШНЯ",15,"#ff8ba8",True)
 def update(self):
  if self.state!="play":return
  dx=(("d" in self.keys or "right" in self.keys)-("a" in self.keys or "left" in self.keys));dy=(("s" in self.keys or "down" in self.keys)-("w" in self.keys or "up" in self.keys))
  self.x=max(45,min(W-45,self.x+dx*4.5));self.y=max(455,min(600,self.y+dy*4.5))
  if dx:self.face=1 if dx>0 else -1
  self.cool=max(0,self.cool-1);self.ally=max(0,self.ally-1);self.inv=max(0,self.inv-1);self.swing=max(0,getattr(self,"swing",0)-1)
  for e in self.enemies[:]:
   if e[2]<=0:self.enemies.remove(e);self.score+=50;continue
   d=self.x-e[0];v=self.y-e[1]
   if abs(d)>52:e[0]+=(1 if d>0 else -1)*e[4]
   if abs(v)>18:e[1]+=(1 if v>0 else -1)*.45
   if abs(d)<55 and abs(v)<60 and self.frame%38==0 and self.inv==0:self.damage(8)
  if self.boss:
   b=self.boss;b[4]+=1;d=self.x-b[0];b[0]+=max(-1.9,min(1.9,d*.006));b[1]=490+math.sin(self.frame/34)*25
   if b[4]%95==0:self.bullets.append([b[0]-30,b[1]-30,-4.5,random.uniform(-1.4,1.4),11])
   if abs(d)<78 and abs(self.y-b[1])<75 and self.frame%42==0 and self.inv==0:self.damage(13)
   if b[2]<=0:self.score+=1500;self.best=max(self.best,self.score);self.state="won";return
  for q in self.bullets[:]:
   q[0]+=q[2];q[1]+=q[3]
   if abs(q[0]-self.x)<24 and abs(q[1]-self.y)<40 and self.inv==0:self.bullets.remove(q);self.damage(12)
   elif q[0]<0 or q[0]>W:self.bullets.remove(q)
  for q in self.pickups[:]:
   if abs(q[0]-self.x)<40 and abs(q[1]-self.y)<45:self.hp=min(100,self.hp+30);self.pickups.remove(q)
  if self.dt>0:self.dt-=1
  if self.hp<=0:
   self.lives-=1
   if self.lives<=0:self.state="lost"
   else:self.hp=100;self.x=130;self.inv=100
  if self.level<4 and not self.enemies:self.level+=1;self.load()
 def damage(self,n):self.hp-=n;self.inv=42
 def draw_pause(self):
  self.scene();self.c.create_rectangle(0,0,W,H,fill="#000000");self.txt(550,270,"ПАУЗА",44);self.txt(550,345,"ESC — продолжить",18,"#7deaff")
 def scene(self):
  self.bg(LEVELS[self.level][0]+f" • УРОВЕНЬ {self.level+1}/5")
  for x,y in self.pickups:self.c.create_oval(x-17,y-17,x+17,y+17,fill="#193e35",outline="#75ffb0",width=3);self.txt(x,y,"+",20,"#75ffb0",True)
  for e in self.enemies:
   self.person(e[0],e[1],"#a84c61");self.c.create_rectangle(e[0]-25,e[1]-119,e[0]+25,e[1]-113,fill="#ff6c83")
   self.c.create_rectangle(e[0]-25,e[1]-119,e[0]-25+50*max(0,e[2])/e[3],e[1]-113,fill="#ffe0a0")
  if self.boss:
   b=self.boss;self.person(b[0],b[1],"#8d3154",1.5,True);self.c.create_rectangle(340,112,760,130,fill="#351b2a",outline="#ff789a",width=2);self.c.create_rectangle(342,114,342+416*max(0,b[2])/b[3],128,fill="#ff527f")
   self.txt(550,94,"ЗДОРОВЬЕ ВИШНИ",14,"#ff9ab2",True);self.txt(550,150,"ФАЗА "+str(1 if b[2]>280 else 2 if b[2]>130 else 3),12,"#ffd3df")
  for q in self.bullets:self.c.create_oval(q[0]-q[4],q[1]-q[4],q[0]+q[4],q[1]+q[4],fill="#ff668a",outline="#ffd2df",width=2)
  if self.inv%8<5 or not self.inv:self.person(self.x,self.y,"#2e91bd")
  if self.swing:self.c.create_arc(self.x+self.face*55-42,self.y-92,self.x+self.face*55+42,self.y-12,start=25 if self.face>0 else 155,extent=130,style="arc",outline="#b7f7ff",width=7)
  if self.ally:self.txt(180,390,"ЛЁХИ НА ПОДХВАТЕ!",14,"#ffc96b",True)
  self.box(18,14,250,68);self.txt(32,29,"HP",11,"#9bb5ca",True,"w");self.c.create_rectangle(68,23,228,39,fill="#341c2b");self.c.create_rectangle(70,25,70+156*max(0,self.hp)/100,37,fill="#63e6a9")
  self.txt(32,51,"ОЧКИ "+str(self.score),12,"#ffc96b",True,"w");self.txt(1055,31,"♥ "*self.lives,15,"#ff6f8e",True,"e");self.txt(1055,54,"ESC — ПАУЗА",10,"#7795ad")
  if self.dt:self.box(170,610,930,660);self.txt(550,635,self.dialogue,14)
 def end(self,win):
  self.bg("РЕМОНТЯШ CHAT • ФИНАЛ");self.txt(550,210,"ВИШНЯ ПОВЕРЖЕН" if win else "АДМИНСКАЯ СМЕНА ОКОНЧЕНА",38,"#7effbd" if win else "#ff7894",True)
  self.txt(550,275,"ЧАТ СНОВА ПОД КОНТРОЛЕМ. ПОКА ЧТО." if win else "Вишня удержал серверную. Попробуй ещё раз.",18)
  self.box(350,390,750,500);self.txt(550,420,"СЧЁТ: "+str(self.score),24,"#ffc96b",True);self.txt(550,470,"ENTER — В ГЛАВНОЕ МЕНЮ",15)
 def tick(self):
  self.frame+=1
  if self.state=="play":self.update();self.scene()
  elif self.state=="pause":pass
  elif self.state=="won":self.end(True)
  elif self.state=="lost":self.end(False)
  self.r.after(16,self.tick)
if __name__=="__main__":
 root=tk.Tk();Game(root);root.mainloop()
