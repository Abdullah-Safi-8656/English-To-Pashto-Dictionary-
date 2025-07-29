import pyttsx3

engine = pyttsx3.init()

user = input("Do you want me to say your name? ")

if(user=='yes'):
    
    engine.say("OK Your name is Engineer Abdullah safi And You Have the bright feauture Dear Abdullah safi KEEP up the good work")
    engine.runAndWait()
elif(user=='no'):
    engine.say("Ok no problem maybe next Time.")
    engine.runAndWait()
else:
    print("Error Occured")