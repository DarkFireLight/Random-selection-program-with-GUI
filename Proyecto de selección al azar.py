from __future__ import unicode_literals
import tkinter as tk
import random
from tkinter import ttk

############ Clase que sirve para renderizar los resultados #############
class LineaResultado(tk.Frame):

    """
    Clase que sirve para reducir código y reutilizarlo en la renderización
    de los resultados al mostar los candidatos seleccionados.
    """
    def __init__(self, parentFrame, escogido, **kwargs):
        super().__init__(

            parentFrame
            ,height='100'
            ,width='950'
            ,background='#4F4C69'
            ,**kwargs

        )# Fin de la iniciación en la superclase
        self.elegido = escogido
        self.lbl_etiquetaInfo = ttk.Label(

            self
            ,text='Nombre del elegido:'
            ,font=("TkDefaultFont", 20)
            ,foreground='#44AA42'
            ,background='#4F4C69'

        )# Fin de la iniciación de la etiqueta
        self.lbl_nombre = ttk.Label(

            self
            ,textvariable=self.elegido
            ,font=("TkDefaultFont", 18)
            ,foreground='#FFC846'
            ,background='#4F4C69'
            ,wraplength=600

        )# Fin de la iniciación de la etiqueta
        self.lbl_etiquetaInfo.place(x=10, y=5)
        self.lbl_nombre.place(x=350, y=5)
    
    # Fin del constructor de clase
# Fin de la clase LineaResultado
########### Sección en donde se implementa la lógica de elección al azar #####
########### que realiza el botón #############################################
def elegir_candidatos():

    """
    Procedimiento que realiza la función de elegir cuatro candidatos de la lista
    que está contenida en el archivo 'Candidatos.txt' al azar y sin repetir nin-
    gún candidato.
    """
    lst_nombresSeleccionados = []
    i_contador = 1
    i_LIMITE_SUPERIOR = numeroParticipantes.get() - 1
    while i_contador <= i_TOTAL_ELEGIDOS:

        i_indiceSeleccionado = random.randint(0, i_LIMITE_SUPERIOR)
        if lst_candidatos[i_indiceSeleccionado] not in lst_nombresSeleccionados:

            lst_nombresSeleccionados.append(lst_candidatos[i_indiceSeleccionado])
            i_contador += 1
        
        # Fin del if que se asegura que el canditado no haya sido elegido antes
    # Fin del while que itera en la selección de candidatos
    i_contador = 0
    while i_contador < i_TOTAL_ELEGIDOS:

        lst_seleccionados[i_contador].set(lst_nombresSeleccionados[i_contador])
        i_contador += 1
    
    # Fin del while que agrega a los candidatos a las variables para que se desplieguen en pantalla
# Fin del procedimiento elegir_candidatos
############# Sección de variables ############
ventanaPrincipal = tk.Tk()# Instancia de la ventana principal
numeroParticipantes = tk.IntVar()
lst_seleccionados = [

    tk.StringVar()
    ,tk.StringVar()
    ,tk.StringVar()
    ,tk.StringVar()

]# Fin de la lista que contendrá los nombres de los seleccionados
with open('Candidatos.txt', 'r') as archivoCandidatos:
 lst_candidatos = archivoCandidatos.readlines()
numeroParticipantes.set(len(lst_candidatos))
i_TOTAL_ELEGIDOS = 4 # Cantidad máxima de personas electas por el programa

############ Sección de configuración de la ventana principal ##########
ventanaPrincipal.title('Programa de selección por turno V0.1')
ventanaPrincipal.geometry('1024x768')
ventanaPrincipal.resizable(width=False, height=False)
######  Sección de instanciación de widgets ######################
lbl_TituloPrincipal = ttk.Label(

    ventanaPrincipal
    ,text='Bienvenido al programa de selección al azar'
    ,font=("TkDefaultFont", 30)
    ,foreground='#0099ff'
    
)# Fin de la instanciación de la etiqueta principal
lbl_TituloPrincipal.place(x=75, y=10)
lbl_NumeroParticipantes = ttk.Label(

    ventanaPrincipal
    ,text='Número de participantes registrados:'
    ,font=("TkDefaultFont", 12)
    
)# Fin de la instancia de la etiqueta
lbl_NumeroParticipantes.place(x=600, y=150)
lbl_numeroParticipantes = ttk.Label(

    ventanaPrincipal
    ,textvariable=numeroParticipantes
    ,foreground='red'
    ,font=("TkDefaultFont", 16)
    
)# Fin de la instancia de caja de texto
lbl_numeroParticipantes.place(x=600, y=170)
btn_eligeCandidatos = ttk.Button(

    ventanaPrincipal
    #,bg ='#008aee'
    ,command=elegir_candidatos
    ,text='Seleccionar candidatos'
    #,font=("TkDefaultFont", 16)

)# Fin de la instancia del botón de selección
btn_eligeCandidatos.place(x=200, y=160)
fieldSet = tk.LabelFrame(

    ventanaPrincipal
    ,text='Candidatos seleccionados'
    ,font=("TkDefaultFont", 14)
    ,background='#4F4C69'
    ,foreground='#0099ff'
    ,width='984'
    ,height='560'

)# Fin de la instancia del marco para la salida de resultados
fieldSet.place(x=20, y=200)
i_posicionVertical = 35
for elegido in lst_seleccionados:

    linea = LineaResultado(fieldSet, elegido)
    linea.place(x=20, y=i_posicionVertical)
    i_posicionVertical += 120

# Fin del for que itera por la lista de los seleccionados'''
ventanaPrincipal.mainloop()
