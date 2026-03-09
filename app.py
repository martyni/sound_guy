import os
import re
import pyttsx3
from time import sleep
#from random_screen import random_update_box , buffer 
from random import randint, choice
from time import sleep
from math import sin, cos, pi

# For Mac, If you face error related to "pyobjc" when running the `init()` method :
# Install 9.0.1 version of pyobjc : "pip install pyobjc>=9.0.1"




class SoundGuy(object):
    #buffer = buffer
    def __init__(self,
                 to_read_file=os.environ["TO_READ"],
                 read_file=os.environ["READ"],
                 wait=os.environ["WAIT"],
                 ping=os.environ["PING"]
                 ):
        self.engine = pyttsx3.init()
        self.to_read_file = to_read_file
        self.read_file = read_file
        self.wait = int(wait)
        self.ping = int(ping)
        self.voices = self.engine.getProperty('voices')
        counter = 0
        '''
        for voice in self.voices:
           print(counter)
           print("ID:", voice.id)
           print("Name:", voice.name)
           print("Languages:", voice.languages)
           print("Gender:", voice.gender)
           print("Age:", voice.age)
           print("-----")
           counter += 1
           '''

    def _set_property(self, engine_property: str,  value: int):
       self.engine.setProperty(engine_property, value) 
       message = f"Set {engine_property} to {value}"
       self.read_aloud(message)

    def _get_property(self, engine_property: str):
       self.engine.getProperty(engine_property) 

    def set_volume(self, value):
       value = int(value) if int(value) < 15 else 15
       self._set_property('volume', value)

    def set_rate(self, value):
       value = int(value)
       self._set_property('rate', value)

    def set_voice(self, voice_number: int):
        self.voice_number = int(voice_number)
        self.voice_number if self.voice_number < len(self.voices) else len(self.voices) -1 
        self.engine.setProperty('voice', self.voices[self.voice_number].id)
        self.language = self.voices[self.voice_number].name
        message = f"Set voice to {self.voice_number}, {self.language}"
        self.read_aloud(message)


    def parse_commands(self, message: str, command="~"):
        pattern = r'^~(?P<command>\w+)(?:\s+(?P<args>.*))?$'
        m = re.match(pattern, message)
        command_matrix = {
                "set_rate": self.set_rate,
                "set_volume": self.set_volume,
                "set_voice": self.set_voice,
                }
        if m:
           command = m.group("command")
           args = m.group("args")
           arg_list = args.split() if args else []
           print(f"found {command} with {arg_list}")
           if command_matrix.get(command):
               command_matrix[command](*arg_list)
           self.empty_file()
           return True
        else:
           return False

    def read_aloud(self, message):
        #self.buffer = random_update_box(self.buffer, 2)
        print(message)
        self.engine.say(message)
        self.engine.runAndWait()
        self.empty_file()

    def empty_file(self):
        with open(self.to_read_file, "w") as to_write:
            to_write.write('')

    def run(self):
       count = 0
       while True:
           sleep(self.wait)
           if os.path.getsize(self.to_read_file) >0:
               try:
                   with open(self.to_read_file, "r") as to_read:
                       message = to_read.read()
                   with open(self.read_file, "a") as read:
                       read.write(message)
                   if self.parse_commands(message):
                       continue
                   self.read_aloud(message)
               except Exception as e:
                   self.empty_file()
                   print(e)
               count = 0
           else:
               if count == self.ping:
                  print(f"Ping every {self.ping} loops")
               count = 0 if count >= self.ping else count + 1



if __name__ == "__main__":
    asty = SoundGuy()
    asty.run()

