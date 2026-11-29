# Program 7
# Owner: Justin
# Mission 13
from DeltaBots_Base import *

def Run(bot=None):
	if bot is None:
		bot = DeltaBots()
	bot.Reset_Gyro()
	bot.Attachment_Time(-1, 800, 800, wait=False)
	bot.Wait_All()
	bot.Gyro_Move(distance=322, velocity=200)
	bot.Attachment_Time(-1, 600, -553)
	bot.Gyro_Move(distance=-130, velocity=300)
	bot.Gyro_Turn(angle=33, velocity=200)
	bot.Gyro_Move(distance=600, velocity=400)
	bot.Attachment_Time(1, 800, -800)
	bot.Stop_All(stop=Stop.COAST)

    

    



	
	


   


if __name__ == "__main__":
    Run()
                                            