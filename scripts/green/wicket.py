import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from core import *
"""Actual packaged movement. Survey target feet in metres; no camera spline bypass of collisions."""
from groundplan import sample
import math,re
heights={'Descent':11.84,'Slope':5.686,'OpenHill':5.7,'Landing':11.84}
heights.update({'RiverUp': 5.123, 'RiverDown': 11.838, 'TerraceUp': 8.36, 'TerraceDown': 11.838, 'UnderCar': 5.113, 'ToBridge': 11.838, 'ToLift': 8.36, 'ByRiver': 5.112})
heights.update({'RiverUpEast': 5.123, 'RiverDownEast': 11.838, 'RiverUpWest': 5.123, 'RiverDownWest': 11.838, 'TerraceUpEast': 8.36, 'TerraceDownEast': 11.838, 'TerraceUpWest': 8.36, 'TerraceDownWest': 11.838, 'InsideWest': 8.37, 'InsideMiddle': 8.37, 'InsideEast': 8.37, 'OutsideWest': 8.37, 'OutsideMiddle': 8.37, 'OutsideEast': 8.37, 'CrossFoyer': 8.37, 'Frontage': 8.37, 'WalkToHall': 8.37})
heights.update({'JetRun': 8.378, 'JetAcross': 8.378, 'NearRail': 8.378, 'BarFront': 8.378, 'BarBehind': 8.378, 'Brollies': 8.378, 'WestEntrance': 4.055, 'EastEntrance': 4.055, 'WestExit': 8.378, 'EastExit': 8.378})
heights.update({'MintKiosk': 5.135, 'Ices': 5.135, 'Trellis': 5.135, 'TrellisOut': 5.135, 'AtTables': 5.135, 'TrailerWalk': 5.135, 'FarrierFront': 5.135, 'UpstreamBase': 5.135, 'UpstreamBridge': 11.842, 'RiverArch': 5.135, 'ByPillars': 5.135, 'Viaduct': 5.135})
heights.update({'SeatBack': 5.135, 'BetweenBenches': 5.135, 'Avenue': 5.135, 'AvenueBack': 5.135, 'Rivershop': 5.135, 'Bikes': 5.135, 'PavementWest': 5.135, 'PavementEast': 5.135, 'ServiceLane': 5.135, 'ServiceReturn': 5.135, 'BusGifts': 5.135, 'Groceries': 5.135, 'Sub': 5.135, 'Luggage': 5.135, 'NorthBankBase': 5.135, 'RailNorth': 5.135, 'NorthGoUp': 5.135, 'NorthGoDown': 11.842})
heights.update({'AscendSouth': 5.129, 'DescendSouth': 11.838, 'AscendMid': 5.129, 'DescendMid': 11.838, 'AscendNorth': 5.129, 'DescendNorth': 11.838, 'WestLiftAccess': 5.129, 'UpperBalcony': 11.838, 'AlongCanopy': 11.838, 'LiftCorner': 5.13, 'NorthRail': 11.838, 'TowardLift': 11.838, 'RevBalcony': 11.838, 'NorthEastDrum': 5.13})
heights.update({'NorthRailBack': 11.838, 'MastTop': 11.838, 'MastTopBack': 11.838, 'MastRoad': 5.139, 'CrossAtMast': 5.153, 'BikeStrip': 5.192, 'BetweenStays': 5.123, 'UnderReturn': 5.138, 'TowardReturn': 5.135, 'ByMemorial': 5.128, 'ToMemorial': 5.142, 'BackOfWall': 5.129, 'CornerPier': 5.131, 'LiftToward': 5.128})
heights.update({'QuayGate': 5.127, 'QuayExit': 5.127, 'RiversidePlane': 5.125, 'RiversideBack': 5.125, 'BoleLeft': 5.125, 'BoleRight': 5.125})
heights.update({'GreenSignal': 5.129, 'SignalShop': 5.131})
pairs={
'AboveHotel':((-195.662, -212.303), (-191.526, -176.705)),
'SignalShop':((-100.37603709714249, 292.83316777848006), (-94.79546619979067, 305.46143687838565)),
'GreenSignal':((-98.12770627440564, 291.96465496249436), (-92.23036030209697, 304.484445714855)),
'QuayGate':((-73.42745734340997, 303.2983933019324), (-68.25483358801958, 300.88481743091216)),
'QuayExit':((-71.46448374531903, 296.30338546396695), (-57.311442762577066, 329.5455826377524)),
'RiversidePlane':((-133.654, 73.417), (-125.89, 116.151)),
'RiversideBack':((-125.399, 116.228), (-133.219, 73.142)),
'HotelLip':((-204.436, -261.732), (-199.734, -222.832)),
'HorseGuards':((-165.166, 28.147), (-155.897, 73.007)),
'AbbeyPlanes':((-188.238, -151.301), (-184.288, -121.753)),
'BoleLeft':((-128.112, 108.716), (-129.132, 100.183)),
'BoleRight':((-131.713, 99.879), (-130.246, 110.058)),
'NorthRailBack':((-77.16707, 289.59383), (-108.24463, 304.02083)),
'MastTop':((-99.86612, 301.86087), (-61.77952, 284.19307)),
'MastTopBack':((-63.95658, 286.22913), (-98.85903, 302.40101)),
'MastRoad':((-98.95426, 292.29547), (-93.78323, 304.83714)),
'CrossAtMast':((-100.62883, 295.71784), (-83.64476, 287.87359)),
'BikeStrip':((-70.56559, 322.81609), (-90.66393, 279.33982)),
'BetweenStays':((-85.71198, 275.57227), (-63.23458, 323.74546)),
'UnderReturn':((-58.32172, 324.78098), (-72.20233, 295.85874)),
'TowardReturn':((-73.41412, 291.1469), (-57.63652, 323.73962)),
'ByMemorial':((-74.85212, 286.1972), (-81.95467, 267.85889)),
'ToMemorial':((-81.76672, 277.54432), (-77.05081, 275.31301)),
'BackOfWall':((-82.28328, 268.54506), (-71.90083, 293.60856)),
'CornerPier':((-75.64334, 294.81134), (-71.19218, 292.77681)),
'LiftToward':((-115.20605, 313.27027), (-110.28457, 310.92368)),
'AscendSouth':((-128.99639, 314.77972), (-105.25111, 305.88181)),
'DescendSouth':((-105.25111, 305.88181), (-128.99639, 314.77972)),
'AscendMid':((-129.43045, 313.62137), (-105.68517, 304.72346)),
'DescendMid':((-105.68517, 304.72346), (-129.43045, 313.62137)),
'AscendNorth':((-129.77327, 312.7065), (-106.028, 303.80859)),
'DescendNorth':((-106.028, 303.80859), (-129.77327, 312.7065)),
'WestLiftAccess':((-115.88469, 313.53022), (-109.3736, 310.5206)),
'UpperBalcony':((-106.63483, 302.95484), (-103.86482, 308.98071)),
'AlongCanopy':((-99.57927, 302.70672), (-107.18506, 306.2841)),
'LiftCorner':((-114.78643, 314.86043), (-96.58181, 306.47489)),
'NorthRail':((-108.66639, 304.21664), (-77.16707, 289.59383)),
'TowardLift':((-102.99983, 307.6023), (-105.7017, 308.63617)),
'RevBalcony':((-104.02656, 309.11203), (-106.79269, 303.19902)),
'NorthEastDrum':((-107.54333, 312.68185), (-100.34987, 309.42269)),
'SeatBack':((160.92411, 135.74058), (158.54372, 128.20353)),
'BetweenBenches':((157.49111, 128.52651), (159.8741, 136.05853)),
'Avenue':((-137.14418, 325.30973), (-105.63899, 310.74704)),
'AvenueBack':((-99.23498, 308.69892), (-135.87722, 325.59031)),
'Rivershop':((-98.75081, 310.85557), (-87.15979, 336.26864)),
'Bikes':((-78.36167, 342.73287), (-94.03083, 309.06999)),
'PavementWest':((-146.4688, 329.54728), (-133.1317, 358.63584)),
'PavementEast':((-124.2316, 355.35281), (-138.4238, 324.70978)),
'ServiceLane':((-144.87427, 324.16431), (-127.64311, 359.242)),
'ServiceReturn':((-128.5968, 358.18755), (-145.309, 323.0332)),
'BusGifts':((-142.31786, 336.78316), (-143.9662, 337.38855)),
'Groceries':((-134.02087, 349.75776), (-137.45588, 351.29517)),
'Sub':((-129.1126, 355.00812), (-134.48292, 357.52781)),
'Luggage':((-135.36326, 353.77452), (-139.85752, 344.02995)),
'NorthBankBase':((-93.50664, 303.90831), (-130.3967, 321.29181)),
'RailNorth':((-89.4813, 345.52157), (-117.95228, 358.18938)),
'NorthGoUp':((-129.6678, 313.69997), (-104.82696, 304.25329)),
'NorthGoDown':((-104.82696, 304.25329), (-129.6678, 313.69997)),
'MintKiosk':((167.80463, 138.44971), (163.16773, 140.13599)),
'Ices':((160.61957, 122.53345), (156.98678, 123.12575)),
'Trellis':((165.9169, 129.92833), (156.94309, 132.77332)),
'TrellisOut':((156.9196, 132.77866), (167.39543, 129.46308)),
'AtTables':((158.54372, 128.20353), (160.92411, 135.74058)),
'TrailerWalk':((158.74123, 113.39019), (169.2224, 146.80928)),
'FarrierFront':((161.92482, 127.97579), (166.93069, 143.40965)),
'UpstreamBase':((193.2001, 165.77735), (190.54435, 167.01031)),
'UpstreamBridge':((172.48567, 175.43946), (186.21972, 169.06327)),
'RiverArch':((218.11616, 160.75542), (218.88044, 162.40166)),
'ByPillars':((214.32626, 163.80817), (225.5962, 187.93594)),
'Viaduct':((215.97195, 162.64614), (221.14574, 160.28494)),
'JetRun':((266.50038, 263.88721), (259.92543, 253.74017)),
'JetAcross':((259.65379, 260.4377), (267.10693, 255.60832)),
'NearRail':((264.57098, 266.88068), (258.44358, 257.42432)),
'BarFront':((253.31837, 249.04755), (245.82225, 237.47887)),
'BarBehind':((261.781, 248.98692), (243.89798, 221.38825)),
'Brollies':((238.11934, 225.66645), (230.96907, 214.63151)),
'WestEntrance':((233.68192, 236.32872), (249.31244, 226.20066)),
'EastEntrance':((259.14215, 274.40566), (274.17766, 264.66315)),
'WestExit':((249.31495, 226.19903), (233.70206, 236.31567)),
'EastExit':((274.21794, 264.63705), (259.07333, 274.45025)),
'RiverUpEast':((213.69598, 232.96097), (208.75492, 215.47881)),
'RiverDownEast':((208.75492, 215.47881), (213.69598, 232.96097)),
'RiverUpWest':((211.32679, 233.63059), (206.38573, 216.14843)),
'RiverDownWest':((206.38573, 216.14843), (211.32679, 233.63059)),
'TerraceUpEast':((219.31502, 209.65901), (208.70932, 212.86609)),
'TerraceDownEast':((208.70932, 212.86609), (219.31502, 209.65901)),
'TerraceUpWest':((220.02765, 212.01562), (209.42194, 215.2227)),
'TerraceDownWest':((209.42194, 215.2227), (220.02765, 212.01562)),
'InsideWest':((239.25633, 225.06913), (252.7804, 216.30598)),
'InsideMiddle':((255.89781, 248.95142), (267.15929, 241.65793)),
'InsideEast':((271.84649, 273.65679), (284.37189, 265.54075)),
'OutsideWest':((252.52779, 216.46966), (240.56551, 224.22082)),
'OutsideMiddle':((267.3143, 241.55511), (255.33104, 249.31986)),
'OutsideEast':((284.43231, 265.50159), (270.84278, 274.30716)),
'CrossFoyer':((282.28911, 271.10374), (246.81098, 216.35257)),
'Frontage':((280.57331, 274.77623), (242.67344, 216.28578)),
'WalkToHall':((236.04399, 208.01862), (245.83065, 223.13515)),
'RiverUp':((212.62834, 233.70957), (207.3639, 215.08323)),
'RiverDown':((207.3639, 215.08323), (212.62834, 233.70957)),
'TerraceUp':((220.08293, 210.71285), (208.33912, 214.26408)),
'TerraceDown':((208.33912, 214.26408), (220.08293, 210.71285)),
'UnderCar':((198.8753, 208.21337), (206.445, 224.51345)),
'ToBridge':((189.7887, 220.64125), (208.05286, 212.17735)),
'ToLift':((214.92251, 205.8602), (206.94529, 209.56371)),
'ByRiver':((202.30822, 219.98207), (210.86342, 238.06052)),
'Bankside':((181.8948, 174.3335), (199.1596, 211.5212)),
'Burger':((191.7583, 178.495), (198.1131, 191.734)),
'Hotdogs':((195.9148, 178.5377), (200.6111, 188.4443)),
'Coffee':((205.7081, 207.1459), (201.7423, 198.6036)),
'Passby':((184.6936, 188.961), (194.1905, 184.7383)),
'Behind':((213.4087, 208.2135), (207.3558, 194.8574)),
'Kiosk':((181.5617,150.4076),(194.5476,146.6846)),
'Archway':((169.3939,126.6611),(183.5026,122.4631)),
'Southwalk':((160.43,113.947),(169.912,146.665)),
'OpenHill':((181.,-13.),(171.,14.45)),
'Footpath':((162.4,8.746),(162.91,37.)),
'Stairs':((175.86566,150.97634),(184.07041,168.5438)),
'Descent':((184.07041,168.5438),(175.86566,150.97634)),
'Westflight':((176.66833,149.76517),(184.99318,167.74443)),
'Landing':((184.99318,167.74443),(176.66833,149.76517)),
'Lawn':((148.,10.421),(160.627,8.996)),
'Curve':((161.8,8.68),(161.97,37.58)),
'Slope':((178.,-13.),(168.,14.45)),
'Border':((155.3,11.2),(154.9,2.1)),
'Whitehall':((-336.712,-12.409),(-332.278,-80.287)),
'Abbey':((-411.234,-423.162),(-409.399,-438.677)),
'Parade':((-451.39,83.517),(-396.118,96.421)),
'Yard':((-547.757,-549.641),(-545.008,-510.374))}
def plan(name,places,key=7100):
    t=0.;lines=[]
    for k,site in enumerate(places):
        a,b=map(np.array,pairs[site])
        yaw=math.degrees(math.atan2(*(b-a)))
        z=heights.get(site,float(sample(a,'height')))
        duration=np.linalg.norm(b-a)/4.38
        print(site,np.round([z,duration,yaw],3))
        def line(s,item):lines.append(f'{t+s:.3f} {item}')
        line(0.,f'at {100*a[1]:.1f} {100*a[0]:.1f} {100*z+2.:.1f} {yaw:.4f} -2.7')
        line(.876,'log '+site+'Start')
        line(1.07,f'shot {key+10*k+0}')
        line(1.222,'down LeftShift');line(1.311,'down W')
        for j in range(1,4):
            q=1.311+duration*j*.245
            line(q,'log '+site+str(j))
            line(q+.1,'shot '+str(key+10*k+j))
        line(1.311+duration,'up W');line(1.367+duration,'up LeftShift')
        line(1.86+duration,'log '+site+'End')
        line(2.143+duration,f'face {yaw+180.:.3f} 4.')
        line(2.969+duration,'shot '+str(key+10*k+4))
        t+=duration+3.422
    line(.043,'end')
    (ROOT/'build/green'/(name+'.qa')).write_text('\n'.join(lines)+'\n',encoding='utf8')
def report(name):
    txt=(ROOT/'captures'/name/'engine.log').read_text(encoding='utf8',errors='replace')
    for loc,(_,dest)in pairs.items():
        got=re.search('THAMES_POINT '+loc+r'End .*?feet=X=([-0-9.]+) Y=([-0-9.]+) Z=([-0-9.]+).*?recovered=(\d+) blocked=(\d+)',txt)
        if got:
            y,x,z,rec,block=map(float,got.groups())
            print(loc,'feet',x*.01,y*.01,z*.01,'delta',round(np.linalg.norm(np.array([x,y])*.01-dest),3),'recovered',int(rec),'blocked',int(block))
if __name__=='__main__':
    if sys.argv[1]=='check':report(sys.argv[2])
    else:plan(sys.argv[1],sys.argv[2:])
