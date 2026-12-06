# Program 8
# Owner: Michael
# Missions, in execution order: Mission6, 7, 12

from DeltaBots_Base import *

def Run(bot=None):
    if bot is None:
            bot = DeltaBots()  
    bot.Reset_Gyro(0)
    #while True:
        #bot.Print_Reflectance()
    #bot.Attachment_Angle(-1, -100, velocity=250,stop=Stop.BRAKE, wait=False)
    
    bot.Attachment_Angle(1, -50, velocity=250,stop=Stop.BRAKE, wait=True)
    bot.Attachment_Angle(1, 100, velocity=250,stop=Stop.BRAKE, wait=False)
    bot.Move_Straight(distance=630, velocity=250,acceleration=400, stop=Stop.BRAKE, wait=True)
    bot.Gyro_Turn(20, pivot=0, velocity=200,acceleration=400, stop=Stop.BRAKE, wait=True)
    bot.Attachment_Angle(-1, -160, velocity=250,stop=Stop.BRAKE, wait=False)
    bot.Move_Straight(distance=120, velocity=250,acceleration=400, stop=Stop.BRAKE, wait=True)  
    bot.Gyro_Turn(47,absolute=True,pivot=0, velocity=900,acceleration=400, stop=Stop.BRAKE, wait=True)
    bot.Move_Straight(distance=300, velocity=250,acceleration=400, stop=Stop.BRAKE, wait=True)
    bot.Attachment_Angle(-1, 160, velocity=1000,stop=Stop.BRAKE, wait=False)
    bot.Attachment_Angle(1, -100, velocity=650,stop=Stop.BRAKE, wait=True)
    bot.Wait(100)
    bot.Attachment_Angle(1, 100, velocity=650,stop=Stop.BRAKE, wait=True)  
    bot.Move_Straight(distance=-200, velocity=250,acceleration=400, stop=Stop.BRAKE, wait=True)
    bot.Attachment_Angle(1, -100, velocity=650,stop=Stop.BRAKE, wait=False)
    bot.Gyro_Turn(-90, absolute=True, pivot=0, velocity=200,acceleration=400, stop=Stop.BRAKE, wait=True)
    bot.Move_Straight(distance=400, velocity=250,acceleration=400, stop=Stop.BRAKE, wait=True)
    bot.Gyro_Turn(45, absolute=True, pivot=0, velocity=200,acceleration=400, stop=Stop.BRAKE, wait=True)
    bot.Move_Straight(distance=500, velocity=100,acceleration=400, stop=Stop.BRAKE, wait=True)   
    bot.Stop_Line(sensor=-1, velocity=-60, reflectance=18,stop=Stop.BRAKE, wait=True)
    #bot.Move_Straight(distance=-30, velocity=100,acceleration=400, stop=Stop.BRAKE, wait=True)
    #bot.Gyro_Turn(-90, pivot=0, velocity=100,acceleration=400, stop=Stop.BRAKE, wait=True)
    #bot.Move_Straight(distance=-1000, velocity=250000,acceleration=400, stop=Stop.BRAKE, wait=True)
    
     
if __name__ == "__main__":
    Run()


