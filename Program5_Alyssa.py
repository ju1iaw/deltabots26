# Program 5
# Owner: Alyssa
# Missions, in execution order: Mission 2

from DeltaBots_Base import *

def Run(bot=None):
    Start_angle = -36
    if bot is None:
            bot = DeltaBots()   
            
    bot.Reset_Gyro(0)
    bot.Attachment_Time(-1, 1500, velocity=300,stop=Stop.COAST, wait=False)
    bot.Gyro_Turn(angle=Start_angle, pivot=-1, time_ms=2000, velocity=400)
    bot.Gyro_Move(direction=Start_angle, distance=550, time_ms=3000,velocity=400, wait=True)
    bot.Attachment_Reset(-1, 0)
    bot.Wait(200)
    bot.Attachment_Angle(-1, -70, velocity=300,stop=Stop.HOLD, wait=True)
    bot.leftDriveMotor.reset_angle(0)
    bot.rightDriveMotor.reset_angle(0)
    bot.Wait(100)
    
    bot.Gyro_Move(direction=Start_angle, distance=-30, velocity=200,time_ms=3000, wait=True)
    bot.Attachment_Angle(-1, -40, velocity=300,stop=Stop.HOLD, wait=False)
    bot.Wait(300)
    bot.Gyro_Move(direction=Start_angle, distance=-40, velocity=200,time_ms=3000, wait=True)
    bot.Attachment_Angle(-1, -20, velocity=300,stop=Stop.HOLD, wait=False)
    bot.Wait(300)    
    bot.Gyro_Move(direction=Start_angle, distance=-40, velocity=200,time_ms=3000, wait=True)
    bot.Attachment_Angle(-1, -40, velocity=300,stop=Stop.HOLD, wait=False)
    bot.Wait(300)
    bot.Gyro_Move(direction=-49, distance=-190, velocity=200,time_ms=3000, wait=True)
    #bot.Attachment_Angle(-1, 100, velocity=300,stop=Stop.HOLD, wait=False)
    bot.Gyro_Move(direction=-13, distance=400, velocity=1000, wait=True)
    bot.Gyro_Move(direction=-16, distance=360, velocity=1000, wait=True)
#    bot.Attachment_Angle(-1, -150, velocity=300,stop=Stop.HOLD, wait=False)
#    bot.Wait(500)
    bot.Gyro_Move(direction=31, distance=700, velocity=900, wait=True)
    
    bot.Wait_All()  

if __name__ == "__main__":
    Run()