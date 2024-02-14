# Kalkulačka
# Erik Leššo, 1. ročník, kruh 36
#zimný semester 2023/2024
#Programování 1 NPRG030

from tkinter import *
import math
from tkinter import ttk

expression = ''
expression_vypis = ''
stav='deg'
shift='off'

class Kalkulačka:
  def __init__(self):
    self.root= Tk()
    self.root.geometry('350x422') #nastavenie rozmerov Kalkulačky
    self.root.resizable(False,False)
    
    self.root.title('Kalkulačka')
    self.obrazovka_frame = self.do_obrazovka_frame()
    self.tlacidla_frame = self.do_tlacidla_frame()
    self.obrazovka = self.do_obrazovka()
    self.obrazovka_vysledok = self.do_obrazovka_vysledok()
    self.obrazovka_stav= self.do_obrazovka_stav()
    self.tlacidla = self.do_tlacidla()
    self.obrazovka_stav.insert(0, stav)
    self.obrazovka_stav.insert(5, '  shift:'+shift)
    self.history= []

  #Výpočet hodnoty tangens vzhľadom na zvolený stav premenných stav a shift
  @staticmethod
  def pocitaj_tangens(cislo):
      result_expression = eval(str(cislo))
      #výpočet tangens pri zvolenej vstupnej hodnote v stupňoch
      if stav == 'deg':             
        radians_angle = math.radians(result_expression)
        result_cosine = math.tan(radians_angle)
        return result_cosine
      #výpočet tangens pri zvolenej vstupnej hodnote v radiánoch
      elif stav =='rad':
              result_cosine = math.tan(result_expression)
              return result_cosine
      #výpočet (tangens)-1 ,výstupom je hodnota v stupňoch
      else:
         result_cos = math.atan(result_expression)
         degrees = result_cos * (180 / math.pi) #vyjadrenie hodnoty v stupňoch
         return degrees
  #Výpočet hodnoty cosinus vzhľadom na zvolený stav premenných stav a shift  
  @staticmethod
  def pocitaj_kosinus(cislo):
      result_expression = eval(str(cislo))
      if stav == 'deg':
        
        radians_angle = math.radians(result_expression)
        result_cosine = math.cos(radians_angle)
      
        return result_cosine
      elif stav =='rad':
              result_cosine = math.cos(result_expression)
              return result_cosine
      else:
         result_cos = math.acos(result_expression)
         degrees = result_cos * (180 / math.pi)
         return degrees
  #Výpočet hodnoty sinus vzhľadom na zvolený stav premenných stav a shift
  @staticmethod
  def pocitaj_sinus(cislo):
      result_expression = eval(str(cislo))
      if stav == 'deg':

        radians_angle = math.radians(result_expression)
        result_sin = math.sin(radians_angle)
      
        return result_sin
      elif stav =='rad':
              result_sin = math.sin(result_expression)
              return result_sin
      else:
         result_sin = math.asin(result_expression)
         degrees = result_sin * (180 / math.pi)
         return degrees                                  
    
  #Metóda pre výpis hodnoty z poľa history na obrazovku
  def label_clicked(self, event):
        global expression
        global expression_vypis
        label_text = event.widget.cget("text")  #získanie hodnoty(výsledku) zo stlačeného widget
        expression+= str(label_text)
        expression_vypis+= str(label_text)
        self.obrazovka.insert(0, expression_vypis)  #vypísanie hodnoty na obrazovku
 
  #Metóda ktorá slúži na zobrazenie poľa history na kalkulačke a prácu s ním
  def show_history(self):

    #vytvorenie prostredia pre položky obsahujúce predchádzajúce výsledky výpočtov
    frame = Frame(self.tlacidla_frame, width=190, bg='white')
    frame.place(x=0, y=0)

    canvas = Canvas(frame, bg='#0e0e40', width=190, height=275)
    canvas.pack(side='left', fill='both', expand=True)

    scrollbar = Scrollbar(frame, orient='vertical', command=canvas.yview)
    scrollbar.pack(side='right', fill='y')
    canvas.configure(yscrollcommand=scrollbar.set)
    
    label_frame = Frame(canvas, bg='white')
    canvas.create_window((0, 0), window=label_frame, anchor='nw')

    #vytvorenie všetkých polí s výsledkami z poľa history
    for i in reversed(self.history):
        label=Label(label_frame, text=i,bg='#15145d',borderwidth=1,justify='center',anchor='center',width=27,fg='#4de5ac')
        label.pack(fill='x')
        label.bind("<Button-1>", self.label_clicked) #nastavenie poľa výsledku umožňujuce volanie metódy zabezpečujúcej výpis daného výsledku na obrazovku

    label_frame.update_idletasks()
    canvas.config(scrollregion=canvas.bbox("all"))

    #nastavenie vlastností tlačidla
    style = ttk.Style()
    style.theme_use('alt')
    style.configure('r.TButton', background = '#4be7aa', foreground = '#14145c',padding=(6,6), borderwidth=0, focuscolor='none',font=('Arial',15,'bold'),justify='center',anchor='center',cursor='hand2')
    #Funkcia ktorá zruší zobrazenie poľa predchádzajúch výsledkov výpočtov
    def close_frame():
      b11 = ttk.Button(self.tlacidla_frame, text='H', command=lambda: self.show_history(), width=5, style='r.TButton').place(x=280, y=0)
      frame.destroy()
      

    b11 = ttk.Button(self.tlacidla_frame, text='H', command=lambda: close_frame(), width=5, style='r.TButton').place(x=280, y=0) #odstránenie tlačidla pre uzavretie poľa history
    
  #Metóda pre výpis stavu funkcií kalkulačky
  def stav(self,stavn,shiftv):
    global stav
    global shift
    stav = stavn
    shift = shiftv
    self.obrazovka_stav.delete(0, END)
    self.obrazovka_stav.insert(0, stav)
    self.obrazovka_stav.insert(3, ' shift:'+shift)
     
  #Metóda ktorá udržuje aplikáciu spustenú a reaguje na používateľské akcie.
  def spusti(self):
    self.root.mainloop()

  #Metóda vytvorenia hlavného rámu pre display kalkulačky 
  def do_obrazovka_frame(self):
     obrazovkaFrame = Frame(self.root,bg='#0e0e40',pady=20) #vytvorenie rámu
     obrazovkaFrame.pack(fill='both') #zabalenie rámu pre zobrazenie na obrazovke
     return obrazovkaFrame
  
  #Metóda vytvorenia poľa pre výpis výrazu pre výpočet
  def do_obrazovka(self):
    obrazovka = Entry(self.obrazovka_frame,bg='#0e0e40',font=("Calibri 15"), borderwidth=0, highlightthickness=0,fg='#49e8a9')
    obrazovka.pack(expand=TRUE,fill='both')
    return obrazovka
  
  #Metóda vytvorenia poľa pre výpis výsledku
  def do_obrazovka_vysledok(self):
    obrazovka_vysledok = Entry(self.obrazovka_frame,bg='#0e0e40',font=("Calibri 35"), borderwidth=0, highlightthickness=0,justify='right',fg='#49e8a9')
    obrazovka_vysledok.pack(expand=TRUE,fill='both')
    return obrazovka_vysledok
  
  #Metóda vytvorenia poľa pre výpis stavu funkcií kalkulačky
  def do_obrazovka_stav(self):
    obrazovka_stav = Entry(self.obrazovka_frame,bg='#0e0e40',font=("Calibri 10"), borderwidth=0, highlightthickness=0,justify='left',fg='#49e8a9')
    obrazovka_stav.pack(expand=TRUE,fill='both')
    return obrazovka_stav
  
  #Metóda vytvorenia hlavného rámu pre tlačidlá kalkulačky
  def do_tlacidla_frame(self):
     tlacidlaFrame = Frame(self.root,bg='#14145c',width=325)
     tlacidlaFrame.pack(expand=True,fill='both')
     return tlacidlaFrame
  
  #Metóda pre vytvorenie samostatných tlačidiel
  def do_tlacidla(self):

    #Štýlovanie tlačidiel (nastavenie výzoru tlačidiel)
    style = ttk.Style()
    style.theme_use('alt')
    style.configure('TButton', background = '#15145d', foreground = '#4be7aa',padding=(6,12), borderwidth=0, focuscolor='none',font=('Arial',15,'bold'),justify='center',anchor='center',cursor='hand2')
    style.configure('r.TButton', background = '#4be7aa', foreground = '#14145c',padding=(6,6), borderwidth=0, focuscolor='none',font=('Arial',15,'bold'),justify='center',anchor='center',cursor='hand2')
    style.map('TButton', background=[('active','#3636a0')]) #nnastavenie zmeny farby pri nadídení na tlačidlo
    button_width = 5
    
    b1 = ttk.Button(self.tlacidla_frame, text='fact', command=lambda: self.vypis('fact('), width=button_width, style='TButton').place(x=0, y=0) #vytvorenie tlačidla a určenie jeho umiestnenia
    b11 = ttk.Button(self.tlacidla_frame, text='H', command=lambda: self.show_history(), width=button_width, style='r.TButton').place(x=280, y=0)#tlačidlo ktoré zavolá metódu na otvorenie rámca s históriou výsledkov
    b2 = ttk.Button(self.tlacidla_frame, text='√', command=lambda: self.vypis('√('), width=button_width, style='TButton').place(x=70, y=0)
    b3 = ttk.Button(self.tlacidla_frame, text='x^2', command=lambda: self.vypis('x^2'), width=button_width, style='TButton').place(x=140, y=0)
    b3 = ttk.Button(self.tlacidla_frame, text='x^n', command=lambda: self.vypis('x^n'), width=button_width, style='r.TButton').place(x=210, y=0)
    b4 = ttk.Button(self.tlacidla_frame, text='sin', command=lambda: self.vypis('sin('), width=button_width, style='TButton').place(x=0, y=40)
    b5 = ttk.Button(self.tlacidla_frame, text='cos', command=lambda: self.vypis('cos('), width=button_width, style='TButton').place(x=70, y=40)
    b6 = ttk.Button(self.tlacidla_frame, text='tan', command=lambda: self.vypis('tan('), width=button_width, style='TButton').place(x=140, y=40)
    b7 = ttk.Button(self.tlacidla_frame, text='deg', command=lambda: self.stav('deg','off'), width=button_width*2+2, style='r.TButton').place(x=210, y=40)
    b8 = ttk.Button(self.tlacidla_frame, text='(', command=lambda: self.vypis('('), width=button_width, style='TButton').place(x=0, y=80)
    b9 = ttk.Button(self.tlacidla_frame, text=')', command=lambda: self.vypis(')'), width=button_width, style='TButton').place(x=70, y=80)
    b0 = ttk.Button(self.tlacidla_frame, text='log(', command=lambda: self.vypis('log('), width=button_width, style='TButton').place(x=140, y=80)
    b11 = ttk.Button(self.tlacidla_frame, text='shift', command=lambda: self.stav('off','on'), width=button_width, style='r.TButton').place(x=210, y=80)
    b11 = ttk.Button(self.tlacidla_frame, text='rad', command=lambda: self.stav('rad','off'), width=button_width, style='r.TButton').place(x=280, y=80)
    b12 = ttk.Button(self.tlacidla_frame, text='7', command=lambda: self.vypis("7"), width=button_width, style='TButton').place(x=0, y=120)
    b13 = ttk.Button(self.tlacidla_frame, text='8', command=lambda: self.vypis('8'), width=button_width, style='TButton').place(x=70, y=120)
    b14 = ttk.Button(self.tlacidla_frame, text='9', command=lambda: self.vypis('9'), width=button_width, style='TButton').place(x=140, y=120)
    b15 = ttk.Button(self.tlacidla_frame, text='DEL', command=lambda: self.vypis('DEL'), width=button_width, style='r.TButton').place(x=210, y=120)
    b16 = ttk.Button(self.tlacidla_frame, text='C', command=lambda: self.vypis('C'), width=button_width, style='r.TButton').place(x=280, y=120)
    b17 = ttk.Button(self.tlacidla_frame, text='4', command=lambda: self.vypis('4'), width=button_width, style='TButton').place(x=0, y=160)
    b18 = ttk.Button(self.tlacidla_frame, text='5', command=lambda: self.vypis('5'), width=button_width, style='TButton').place(x=70, y=160)
    b19 = ttk.Button(self.tlacidla_frame, text='6', command=lambda: self.vypis('6'), width=button_width, style='TButton').place(x=140, y=160)
    b20 = ttk.Button(self.tlacidla_frame, text='×', command=lambda: self.vypis('×'), width=button_width, style='r.TButton').place(x=210, y=160)
    b21 = ttk.Button(self.tlacidla_frame, text='/', command=lambda: self.vypis('/'), width=button_width, style='r.TButton').place(x=280, y=160)
    b22 = ttk.Button(self.tlacidla_frame, text='1', command=lambda: self.vypis('1'), width=button_width, style='TButton').place(x=0, y=200)
    b23 = ttk.Button(self.tlacidla_frame, text='2', command=lambda: self.vypis('2'), width=button_width, style='TButton').place(x=70, y=200)
    b24 = ttk.Button(self.tlacidla_frame, text='3', command=lambda: self.vypis('3'), width=button_width, style='TButton').place(x=140, y=200)
    b24 = ttk.Button(self.tlacidla_frame, text='+', command=lambda: self.vypis('+'), width=button_width, style='r.TButton').place(x=210, y=200)
    b26 = ttk.Button(self.tlacidla_frame, text='-', command=lambda: self.vypis('-'), width=button_width, style='r.TButton').place(x=280, y=200)
    b27 = ttk.Button(self.tlacidla_frame, text='.', command=lambda: self.vypis('.'), width=button_width).place(x=0, y=240)
    b28 = ttk.Button(self.tlacidla_frame, text='0', command=lambda: self.vypis('0'), width=button_width).place(x=70, y=240)
    b29 = ttk.Button(self.tlacidla_frame, text='ANS', command=lambda: self.vypis('ANS'), width=button_width).place(x=140, y=240)
    b30 = ttk.Button(self.tlacidla_frame, text='=', command=lambda: self.calculate_result(), width=button_width*2+2, style='r.TButton').place(x=210, y=240) #Tlačidlo ktoré zavolá metódu na výpočet výrazu
    
     
  #Metóda ktorá detekuje stav stlačeného tlačidla a na základe neho, požadovanú hodnotu vloží do samostatnej premennej na výpočet a do premennej na výpis ,ktoré su neskor spracované
  def vypis(self,char):
    
    global expression #premenná do ktorej sa ukladajú hodnoty pre výpočet
    global expression_vypis #premenná do ktorej sa ukladajú hodnoty pre výpis
    global stav

    #Použitie predchadzajuceho vysledku pre nasledujucu prácu uživateľa
    if char =='ANS':
        expression +=str(self.history[-1]) 
        expression_vypis+=str(self.history[-1])

    elif char == 'cos(':
       expression += "self.pocitaj_kosinus("
       expression_vypis+= char

    elif char == 'sin(':
       expression += "self.pocitaj_sinus("
       expression_vypis+= char

    elif char == 'tan(':
       expression += "self.pocitaj_tangens("
       expression_vypis+= char

    elif char == 'fact(':
       expression += "math.factorial("
       expression_vypis+= char

    elif char == 'log(':
       expression += 'math.log('
       expression_vypis+= char

    elif char == '√(':
       expression+='math.sqrt('
       expression_vypis+= char

    elif char =='x^n':
       expression = expression+'**'
       expression_vypis += '^'
    elif char =='x^2':
       expression = expression+'**2'
       expression_vypis += '^2'
    elif char == '×':
        expression = expression+'*'
        expression_vypis+=char
    elif char == 'DEL':
        expression = expression[:-1]
        expression_vypis = expression_vypis[:-1]
    # vymazanie celého počitaného výrazu
    elif char == 'C':
        expression = ""
        expression_vypis = ''
    #Práca s klasickými matematickými operáciami        
    elif char in ['+', '-', '*', '/', '^']:
        if expression and expression[-1] in ['+', '-', '*', '/', '^']:
            expression = expression[:-1] + char
            expression_vypis = expression_vypis[:-1] + char
        else:
            expression += char
            expression_vypis += char
    else:
        expression += char
        expression_vypis += char

    self.obrazovka.delete(0, END)
    self.obrazovka_vysledok.delete(0, END) #vynulovanie (reset) obrazovky
    self.obrazovka.insert(0, expression_vypis) #vloženie nového výsledku

  #Metóda ktorá po stlačení tlačidla '=' spravuje celý daný výraz v premennej expression ,vypíše ho na display a uloží do histórie výsledkov
  def calculate_result(self):
    global expression

    try:
        print(expression)
        result = eval(str(expression)) #výpočet celého výrazu
        self.history.append(result) #pridanie výsledku medzi položky history pre nasledujúce operácie s nimi
        expression = str(round(result,4))
        self.obrazovka.delete(0, END)
        self.obrazovka_vysledok.delete(0, END)
        self.obrazovka_vysledok.insert(0, expression)
    except Exception as e:
        #Výpis výrazu 'Error' ak nastane chyba
        self.obrazovka.delete(0, END)
        self.obrazovka_vysledok.delete(0, END)
        self.obrazovka_vysledok.insert(0, "Error")

if __name__ == '__main__':
  cal = Kalkulačka()
  cal.spusti()
 