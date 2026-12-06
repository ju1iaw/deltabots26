# Program 3
# Owner: Richard
# Missions, in execution order: Mission 9, Mission 8

from DeltaBots_Base import *

def Run(bot=None):
    if bot is None:
        bot = DeltaBots()   
    bot.Reset_Gyro(0)
    bot.Attachment_Time(1,800,600, wait=True)
    bot.Attachment_Angle(1, 800, 30, timeout_ms=2000, wait=False)
    # bot.Attachment_Time(1,700,500, wait=False)
    bot.Attachment_Time(-1, 2000, 500, wait=False)
    bot.Gyro_Move(30,620,250)
    bot.Gyro_Move(60,85,250)
    bot.Gyro_Turn(-60,0,300)
    bot.Gyro_Move(0,110,150)
    #_____________________________ do not delete
    bot.Attachment_Angle(1,-280,300)
    bot.Wait(200)
    bot.Attachment_Angle(1,80,300)
    # bot.Gyro_Move(20,-130,300)
    # bot.Attachment_Angle(1,-325,300)
    bot.Gyro_Move(0 ,60,200)
    bot.Attachment_Angle(-1, -1750 ,600)
    print('attachment -1900 done')
    # bot.Gyro_Move(0,100,3000)
    bot.Gyro_Move(30,-850,700)

if __name__ == "__main__":
    Run()

