#server process

import time
import random

def run_server():
    print("server startedd")
    
    while True:
        time.sleep(1)
        print("Serving requests...")
        
        if random.randint(1, 8) == 1:
            raise Exception("Server crashed")
        
        
#Supervisor

import time

def supervisor():
    while True:
        try:
            run_server()
        except Exception as e:
            print("Failure detected: ", e)
            print("Restarting server...")
            time.sleep(2)
            
    