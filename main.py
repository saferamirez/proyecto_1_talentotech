
import speech_recognition as sr
import pyttsx3
import datetime

engine = pyttsx3.init()

def iniciar():
   r= sr.Recognizer()

   with sr.Microphone() as source:
      r.adjust_for_ambient_noise(source)

      try:
         print ("Escuchando...")
         audio = r.listen(source, timeout=20, phrase_time_limit=20)
      except sr.WaitTimeoutError:
         print("paila")
         engine.say("Lo lamento pero no escuche")
         engine.runAndWait()
         return
   try:
      print("Analizando la cosa")
      texto_reconocido = r.recognize_google(audio, language= "es-ES")
      engine.say("Se lo que dijiste, pero no soy chat gpt. Por ahora te puedo decir la hora, " + decir_la_hora())
      engine.runAndWait()
   except Exception :
      print("Paila")
      engine.say("Lo lamento, veo que no pagaste la consulta")
      engine.runAndWait()



def decir_la_hora():
    hora_actual = datetime.datetime.now().strftime("%I:%M %p")
    return f"Son las {hora_actual}"



iniciar()