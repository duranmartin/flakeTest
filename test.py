import rocketcea
from rocketcea.cea_obj import CEA_Obj

print(rocketcea.__version__)

ispObject = CEA_Obj( oxName='LOX', fuelName='RP-1' )
isp = ispObject.get_Isp(Pc=500, MR=2.5, eps=50)

print(isp)