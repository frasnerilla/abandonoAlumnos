# Importamos pickle para guardar el modelo entrenado en un archivo .pkl
import pickle
# Importamos el re para poder trabajar con los datos que se sacan del texto
import re
# Impotamos pandas para trabajar con datos en forma de tablas(DataFrames)
import pandas as pd

# ---------- CARGAR MODELO ----------
with open(
        "modelo_abandono.pkl", # modelo_abandono.pkl es el archivo donde se guarda el modelo
        "rb") as f:      # rb significa informaticamente hablando read binary, 
                         # como los modelos guardaros con pickle se almacenan en formato binario por eso se encesita el rb
                         # ...as f es una forma de abrir archivos, cuando termina el bloque lo cierra automáticamente
    
    modelo = pickle.load(f) #Lee el archivo, reconstruye el objeto original, recupera el .dump solo necesita el valor a leer --> cargar


# ---------- LEER TEXTO ----------
with open("transcripcion.txt", "r", encoding="utf-8") as f: # Se abre el archivo .txt("El que ha colgado el usuario") en modo lectura, le indica como interpretar carácteres
    
    texto = f.read().lower() # Lee el contenido y lo guarda en la variable texto, lo pone en minusculas para que no haya confusiones de mayúsuclas

print("Texto detectado:", texto)


# ---------- EXTRAER DATOS ----------
#Funcion a la que le pasas el patron que tiene que hacer, donde está,
def extraer(patron, texto, tipo=float, default=0): #No existe double en python
    match = re.search(patron, texto)#Busca el patrón dentro del texto
    return tipo(match.group(1)) if match else default #un patron es edad(\d+), el gruoup (1) = group(34)


# ----------- EXTRACCIONES DE LOS DATOS --------------
# ----------- Expresiones regulareS --------------
# r --> raw string (cadena cruzada, le dice a python que no interprete \n o \t, solo el \)
# 1. busca palabra en concreto 2. busca un espacio 3. grupo capturado(lo que esté dentro lo guarda) 4. \d --> cualquier numero 0-9 5. + --> 1 o + numeros
edad = extraer(r"edad (\d+)", texto, int)
faltas = extraer(r"faltas (\d+)", texto, int)
nota = extraer(r"nota (\d+\.?\d*)", texto, float) # Hablamos de decimales: \d+ --> 1 o + numeros, \.? --> el . es opcional \d* --> 0 o más numeros
                                                                                #Tiene que llevar \. porque el . lo asocia como a todo no como un .
horas = extraer(r"horas (\d+)", texto, int)

repite = 1 if "repite si" in texto else 0
trabaja = 1 if "trabaja si" in texto else 0

if "motivacion alta" in texto:
    motivacion = 2
elif "motivacion media" in texto:
    motivacion = 1
else:
    motivacion = 0

# Uso un DF par aguardar los datos anteriores
datos = pd.DataFrame([{
    "edad" : edad,
    "faltas": faltas,
    "nota": nota,
    "repite": repite,
    "trabaja": trabaja,
    "horas_estudio": horas,
    "motivacion": motivacion
}])

# Imprimo esos datos
print("Datos interpretados:", datos)


# ---------- PREDICCIÓN ----------
pred = modelo.predict(datos)[0]


    
# --- GUARDAR RESULTADO PARA EL HTML ---
# Creo una lista vacía
salida = []
#Añado la edad, y todas las demás variables
salida.append(f"edad {edad}")
salida.append(f"faltas {faltas}")
salida.append(f"nota {nota}")
salida.append(f"repite {'si' if repite == 1 else 'no'}")
salida.append(f"trabaja {'si' if trabaja == 1 else 'no'}")
salida.append(f"horas {horas}")
salida.append(f"motivacion {'alta' if motivacion == 2 else 'media' if motivacion == 1 else 'baja'}")

# pred es el número que devuelve el modelo
abandono_txt = "alta" if pred >= 0.5 else "baja"
salida.append(f"prediccion {abandono_txt}")

with open("salida_prediccion.txt", "w", encoding="utf-8") as f: # Mismo mecanimos que lectura, pero este de escritura, primero hace un salto de linea, los une de esa forma
    f.write("\n".join(salida))

print("Guardado en salida_prediccion.txt")