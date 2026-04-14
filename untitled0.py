# -*- coding: utf-8 -*-
"""
Created on Tue Mar 17 22:08:49 2026

@author: joshu

Glossary:
Bd = Bulk density
Dv = Darcy Velocity
CSA = Cross Sectional Area
EM = Elastic moduli
k = Proportional permeability (m^2
Perm = Proportional Permeability (mD)
PFD = Pore Fluid Density
Q = Brine Flow Rate 
Re = Reynolds number
S = Specific surface area of particles per unit volume
surfArea = Surface area
Vp = P wave velocity
Vs = S wave velocity


"""

import numpy as np
import openpyxl
from statistics import mean
import matplotlib.pyplot as plt

filePath = r"C:\Users\joshu\OneDrive - Nottingham Trent University\Year 3\Fluid Dynamics\AWLE\OASIS_dataset.xlsx"

WB = openpyxl.load_workbook(filePath, data_only = True)

sheet1 = WB["Info"]
sheet2 = WB["samples_properties"]
sheet3 = WB["ST1-BCFT"]
sheet4 = WB["ST2-BCFT"]
sheet5 = WB["ST3-BCFT"]
sheet6 = WB["HMA before BCFT"]
sheet7 = WB["HMA after BCFT"]

length1 = sheet2["B3"].value
surfAreaData = []
CSAData = []
volumeData = []
porosityVolData = []

Qbrine1Data = []
QCO2_1Data = []
QbrineIMB1Data = []
Qbrine2Data = []
QCO2_2Data = []
QbrineIMB2Data = []
Qbrine3Data = []
QCO2_3Data = []
QbrineIMB3Data = []
QbrineAVG = []
QCO2AVG = []
QIMBAVG = []

dimensions = sheet2["B3":"C5"]
for cell1, cell2 in dimensions:
    surfArea = ((2*np.pi*cell1.value*(cell2.value/2))+(2*np.pi*(cell2.value/2)**2)/100**2)
    CSA = (np.pi*((cell2.value/2)**2))/100**2
    volume = (((np.pi*(cell2.value/2)**2)*cell1.value)/100**3)
    if surfArea != 0 and surfArea is not None:
        surfAreaData.append(surfArea)
    if CSA != 0 and CSA is not None:
        CSAData.append(CSA)
    if volume != 0 and volume is not None:
        volumeData.append(volume)


dimensions = sheet2["E3":"E5"]
for i, (cell1,) in enumerate(dimensions):
    porosityVol = (volumeData[i]*cell1.value)
    porosityVolData.append(porosityVol)
    #print(f"Porosity volume (m^3) = {porosityVol}")

dimensions = sheet3["S2":"S10"]
for (cell1,) in dimensions:
    Qbrine1 = cell1.value
    if Qbrine1 != 0 and Qbrine1 is not None:
        Qbrine1Data.append(Qbrine1)

dimensions = sheet3["T11":"T37"]
for (cell1,) in dimensions:
    QCO2_1 = cell1.value
    if QCO2_1 != 0 and QCO2_1 is not None:
        QCO2_1Data.append(QCO2_1)

dimensions = sheet3["S38":"S45"]
for (cell1,) in dimensions:
    QbrineIMB1 = cell1.value
    if QbrineIMB1 != 0 and QbrineIMB1 is not None:
        QbrineIMB1Data.append(QbrineIMB1)

dimensions = sheet4["S2":"S16"]
for (cell1,) in dimensions:
    Qbrine2 = cell1.value
    if Qbrine2 != 0 and Qbrine2 is not None:
        Qbrine2Data.append(Qbrine2)
    
dimensions = sheet4["T17":"T44"]
for (cell1,) in dimensions:
    QCO2_2 = cell1.value
    if QCO2_2 != 0 and QCO2_2 is not None:
        QCO2_2Data.append(QCO2_2)

dimensions = sheet4["S45":"S53"]
for (cell1,) in dimensions:
    QbrineIMB2 = cell1.value
    if QbrineIMB2 != 0 and QbrineIMB2 is not None:
        QbrineIMB2Data.append(QbrineIMB2)
    
dimensions = sheet5["S2":"S12"]
for (cell1,) in dimensions:
    Qbrine3 = cell1.value
    if Qbrine3 != 0 and Qbrine3 is not None:
        Qbrine3Data.append(Qbrine3)
    
dimensions = sheet5["T13":"T67"]
for (cell1,) in dimensions:
    QCO2_3 = cell1.value
    if QCO2_3 != 0 and QCO2_3 is not None:
        QCO2_3Data.append(QCO2_3)    
    
dimensions = sheet5["S68":"S83"]
for (cell1,) in dimensions:
    QbrineIMB3 = cell1.value
    if QbrineIMB3 != 0 and QbrineIMB3 is not None:
        QbrineIMB3Data.append(QbrineIMB3)
    
    
Qbrine1AVG = mean(Qbrine1Data)/6E7
Qbrine2AVG = mean(Qbrine2Data)/6E7
Qbrine3AVG = mean(Qbrine3Data)/6E7

QCO2_1AVG = mean(QCO2_1Data)/6E7
QCO2_2AVG = mean(QCO2_2Data)/6E7
QCO2_3AVG = mean(QCO2_3Data)/6E7

QbrineIMB1AVG = mean(QbrineIMB1Data)/6E7
QbrineIMB2AVG = mean(QbrineIMB2Data)/6E7
QbrineIMB3AVG = mean(QbrineIMB3Data)/6E7

QbrineAVG.append(Qbrine1AVG)
QbrineAVG.append(Qbrine2AVG)
QbrineAVG.append(Qbrine3AVG)
QCO2AVG.append(QCO2_1AVG)
QCO2AVG.append(QCO2_2AVG)
QCO2AVG.append(QCO2_3AVG)
QIMBAVG.append(QbrineIMB1AVG)
QIMBAVG.append(QbrineIMB2AVG)
QIMBAVG.append(QbrineIMB3AVG)

brineDVData = []
CO2DVData = []
IMBDVData = []

for i in range(len(CSAData)):
    brineDV = QbrineAVG[i]/CSAData[i]
    brineDVData.append(brineDV)
    
for i in range(len(CSAData)):
    CO2DV = QCO2AVG[i]/CSAData[i]
    CO2DVData.append(CO2DV)
    
for i in range(len(CSAData)):
    IMBDV = QIMBAVG[i]/CSAData[i]
    IMBDVData.append(IMBDV)

PFDbrine1Data = []
PFDbrine2Data = []
PFDbrine3Data = []
PFDCO2_1Data = []
PFDCO2_2Data = []
PFDCO2_3Data = []
PFDIMB1Data = []
PFDIMB2Data = []
PFDIMB3Data = []


dimensions = sheet3["V2":"V10"]
for (cell1,) in dimensions:
    PFDbrine1 = cell1.value
    if PFDbrine1 != 0 and PFDbrine1 is not None:
        PFDbrine1Data.append(PFDbrine1)
    
dimensions = sheet3["V11":"V37"]
for (cell1,) in dimensions:
    PFDCO2_1 = cell1.value
    if PFDCO2_1 != 0 and PFDCO2_1 is not None:
        PFDCO2_1Data.append(PFDCO2_1)   
    
dimensions = sheet3["V38":"V45"]
for (cell1,) in dimensions:
    PFDIMB1 = cell1.value
    if PFDIMB1 != 0 and PFDIMB1 is not None:
        PFDIMB1Data.append(PFDIMB1)    

dimensions = sheet4["V2":"V16"]
for (cell1,) in dimensions:
    PFDbrine2 = cell1.value
    if PFDbrine2 != 0 and PFDbrine2 is not None:
        PFDbrine2Data.append(PFDbrine2)
    
dimensions = sheet4["V17":"V44"]
for (cell1,) in dimensions:
    PFDCO2_2 = cell1.value
    if PFDCO2_2 != 0 and PFDCO2_2 is not None:
        PFDCO2_2Data.append(PFDCO2_2)  
    
dimensions = sheet4["V45":"V53"]
for (cell1,) in dimensions:
    PFDIMB2 = cell1.value
    if PFDIMB2 != 0 and PFDIMB2 is not None:
        PFDIMB2Data.append(PFDIMB2) 
    
dimensions = sheet5["Y2":"Y12"]
for (cell1,) in dimensions:
    PFDbrine3 = cell1.value
    if PFDbrine3 != 0 and PFDbrine2 is not None:
        PFDbrine3Data.append(PFDbrine3)
    
dimensions = sheet5["V13":"V67"]
for (cell1,) in dimensions:
    PFDCO2_3 = cell1.value
    if PFDCO2_3 != 0 and PFDCO2_3 is not None:
        PFDCO2_3Data.append(PFDCO2_3)
    
dimensions = sheet5["V68":"V73"]
for (cell1,) in dimensions:
    PFDIMB3 = cell1.value
    if PFDIMB3 != 0 and PFDIMB3 is not None:
        PFDIMB3Data.append(PFDIMB3)

dimensions = sheet5["Y74":"Y83"]
for (cell1,) in dimensions:
    PFDIMB3 = cell1.value
    if PFDIMB3 != 0 and PFDIMB3 is not None:
        PFDIMB3Data.append(PFDIMB3)

PFDbrine1AVG = mean(PFDbrine1Data)
PFDbrine2AVG = mean(PFDbrine2Data)
PFDbrine3AVG = mean(PFDbrine3Data)

PFDCO2_1AVG = mean(PFDCO2_1Data)
PFDCO2_2AVG = mean(PFDCO2_2Data)
PFDCO2_3AVG = mean(PFDCO2_3Data)

PFDIMB1AVG = mean(PFDIMB1Data)
PFDIMB2AVG = mean(PFDIMB2Data)
PFDIMB3AVG = mean(PFDIMB3Data)

PFDbrineAVG = []
PFDCO2AVG = []
PFDIMBAVG = []

PFDbrineAVG.append(PFDbrine1AVG)
PFDbrineAVG.append(PFDbrine2AVG)
PFDbrineAVG.append(PFDbrine3AVG)

PFDCO2AVG.append(PFDCO2_1AVG)
PFDCO2AVG.append(PFDCO2_2AVG)
PFDCO2AVG.append(PFDCO2_3AVG)

PFDIMBAVG.append(PFDIMB1AVG)
PFDIMBAVG.append(PFDIMB2AVG)
PFDIMBAVG.append(PFDIMB3AVG)

viscosityBrine = 1.08E-3
viscosityCO2 = 8.09E-5

Length = [1.86/100, 1.91/100, 2/100]

ReBrineData = []
ReCO2Data = []
ReIMBData = []

for i in range (len(Length)):
    ReBrine = (PFDbrineAVG[i]*brineDVData[i]*Length[i])/viscosityBrine
    ReBrineData.append(ReBrine)

for i in range (len(Length)):
    ReCO2 = (PFDCO2AVG[i]*CO2DVData[i]*Length[i])/viscosityCO2
    ReCO2Data.append(ReCO2)
    
for i in range (len(Length)):
    ReIMB = (PFDIMBAVG[i]*IMBDVData[i]*Length[i])/viscosityBrine
    ReIMBData.append(ReIMB)
    
Porosity =[0.2221, 0.2810, 0.2184]
Tortuosity = []

for i in range(len(Porosity)):
    T = (1+(Porosity[i]**-1))/2
    Tortuosity.append(T)
    
S = []

#S = ((1-Clay Fraction)*(6/grain size))+(Clay fraction*(6/clay grain size))
#Clay grain size found by taking given % of grain size

S1 = ((1-0.08)*(6/120E-6))+(0.08*(6/(0.26*120E-6))) 
S2 = ((1-0.043)*(6/25E-6))+(0.043*(6/(0.103*25E-6)))
S3 = ((1-0.101)*(6/120E-6))+(0.101*(6/(0.173*120E-6)))

S.append(S1)
S.append(S2)
S.append(S3)

Perm = []

for i in range(len(S)):
    k = (Porosity[i]**3)/((S[i]**2)*(Tortuosity[i]**2))
    k = k/9.869E-16
    Perm.append(k)

VsBrine1Data = []
VsBrine2Data = []
VsBrine3Data = []

VsCO2_1Data = []
VsCO2_2Data = []
VsCO2_3Data = []

VsIMB1Data = []
VsIMB2Data = []
VsIMB3Data = []



dimensions = sheet3["G2":"I10"]
for row in dimensions:
    VsBrine1 = (row[0].value + row[2].value)/2
    VsBrine1Data.append(VsBrine1)
    
dimensions = sheet3["G11":"I37"]
for row in dimensions:
    VsCO2_1 = (row[0].value + row[2].value)/2
    VsCO2_1Data.append(VsCO2_1)

dimensions = sheet3["G38":"I45"]
for row in dimensions:
    VsIMB1 = (row[0].value + row[2].value)/2
    VsIMB1Data.append(VsIMB1)
    
dimensions = sheet4["G2":"I16"]
for row in dimensions:
    if row[0].value != "No data" and row[2].value != "No data" and row[0].value is not None and row[2].value is not None:
        VsBrine2 = (row[0].value + row[2].value)/2
        VsBrine2Data.append(VsBrine2)

dimensions = sheet4["G17":"I45"]
for row in dimensions:
    VsCO2_2 = (row[0].value + row[2].value)/2
    VsCO2_2Data.append(VsCO2_2)

dimensions = sheet4["G46":"I53"]
for row in dimensions:
    VsIMB2 = (row[0].value + row[2].value)/2
    VsIMB2Data.append(VsIMB2)

dimensions = sheet5["G2":"G12"]
for (cell1,) in dimensions:
    VsBrine3 = cell1.value
    VsBrine3Data.append(VsBrine3)
    
dimensions = sheet5["G13":"G67"]
for (cell1,) in dimensions:
    VsCO2_3 = cell1.value
    VsCO2_3Data.append(VsCO2_3)

dimensions = sheet5["G68":"G83"]
for (cell1,) in dimensions:
    VsIMB3 = cell1.value
    VsIMB3Data.append(VsIMB3)

VsBrine1AVG = mean(VsBrine1Data)*1000
VsBrine2AVG = mean(VsBrine2Data)*1000
VsBrine3AVG = mean(VsBrine3Data)*1000

VsCO2_1AVG = mean(VsCO2_1Data)*1000
VsCO2_2AVG = mean(VsCO2_2Data)*1000
VsCO2_3AVG = mean(VsCO2_3Data)*1000

VsIMB1AVG = mean(VsIMB1Data)*1000
VsIMB2AVG = mean(VsIMB2Data)*1000
VsIMB3AVG = mean(VsIMB3Data)*1000

VsBrine = []
VsCO2 = []
VsIMB = []

VsBrine.append(VsBrine1AVG)
VsBrine.append(VsBrine2AVG)
VsBrine.append(VsBrine3AVG)

VsCO2.append(VsCO2_1AVG)
VsCO2.append(VsCO2_2AVG)
VsCO2.append(VsCO2_3AVG)

VsIMB.append(VsIMB1AVG)
VsIMB.append(VsIMB2AVG)
VsIMB.append(VsIMB3AVG)


VpBrine1Data = []
VpBrine2Data = []
VpBrine3Data = []

VpCO2_1Data = []
VpCO2_2Data = []
VpCO2_3Data = []

VpIMB1Data = []
VpIMB2Data = []
VpIMB3Data = []


dimensions = sheet3["E2":"E10"]
for (cell1,) in dimensions:
    VpBrine1 = cell1.value
    VpBrine1Data.append(VpBrine1)
    
dimensions = sheet3["E11":"E37"]
for (cell1,) in dimensions:
    VpCO2_1 = cell1.value
    VpCO2_1Data.append(VpCO2_1)   
    
dimensions = sheet3["E38":"E45"]
for (cell1,) in dimensions:
    VpIMB1 = cell1.value
    VpIMB1Data.append(VpIMB1)
    
dimensions = sheet4["E2":"E16"]
for (cell1,) in dimensions:
    VpBrine2 = cell1.value
    VpBrine2Data.append(VpBrine2)

dimensions = sheet4["E17":"E44"]
for (cell1,) in dimensions:
    VpCO2_2 = cell1.value
    VpCO2_2Data.append(VpCO2_2)
    
dimensions = sheet4["E45":"E53"]
for (cell1,) in dimensions:
    VpIMB2 = cell1.value
    VpIMB2Data.append(VpIMB2)
    
dimensions = sheet5["E2":"E12"]
for (cell1,) in dimensions:
    VpBrine3 = cell1.value
    VpBrine3Data.append(VpBrine3)
    
dimensions = sheet5["E13":"E67"]
for (cell1,) in dimensions:
    VpCO2_3 = cell1.value
    VpCO2_3Data.append(VpCO2_3)
    
dimensions = sheet5["E68":"E83"]
for (cell1,) in dimensions:
    VpIMB3 = cell1.value
    VpIMB3Data.append(VpIMB3)

VpBrine1AVG = mean(VpBrine1Data)*1000
VpBrine2AVG = mean(VpBrine2Data)*1000
VpBrine3AVG = mean(VpBrine3Data)*1000

VpCO2_1AVG = mean(VpCO2_1Data)*1000
VpCO2_2AVG = mean(VpCO2_2Data)*1000
VpCO2_3AVG = mean(VpCO2_3Data)*1000

VpIMB1AVG = mean(VpIMB1Data)*1000
VpIMB2AVG = mean(VpIMB2Data)*1000
VpIMB3AVG = mean(VpIMB3Data)*1000

VpBrine = []
VpCO2 = []
VpIMB = []

VpBrine.append(VpBrine1AVG)
VpBrine.append(VpBrine2AVG)
VpBrine.append(VpBrine3AVG)

VpCO2.append(VpCO2_1AVG)
VpCO2.append(VpCO2_2AVG)
VpCO2.append(VpCO2_3AVG)

VpIMB.append(VpIMB1AVG)
VpIMB.append(VpIMB2AVG)
VpIMB.append(VpIMB3AVG)    
    
BdBrine1Data = []
BdBrine2Data = []
BdBrine3Data = []

BdCO2_1Data = []
BdCO2_2Data = []
BdCO2_3Data = []

BdIMB1Data = []
BdIMB2Data = []
BdIMB3Data = []
    
dimensions = sheet3["W2":"W10"]
for (cell1,) in dimensions:
    BdBrine1 = cell1.value
    BdBrine1Data.append(BdBrine1)
        
dimensions = sheet3["W11":"W37"]
for (cell1,) in dimensions:
    BdCO2_1 = cell1.value
    BdCO2_1Data.append(BdCO2_1)

dimensions = sheet3["W38":"W45"]
for (cell1,) in dimensions:
    BdIMB1 = cell1.value
    BdIMB1Data.append(BdIMB1) 

dimensions = sheet4["W2":"W16"]
for (cell1,) in dimensions:
    BdBrine2 = cell1.value
    BdBrine2Data.append(BdBrine2)

dimensions = sheet4["W17":"W44"]
for (cell1,) in dimensions:
    BdCO2_2 = cell1.value
    BdCO2_2Data.append(BdCO2_2)
    
dimensions = sheet4["W45":"W53"]
for (cell1,) in dimensions:
    BdIMB2 = cell1.value
    BdIMB2Data.append(BdIMB2)

dimensions = sheet5["Z2":"Z12"]
for (cell1,) in dimensions:
    BdBrine3 = cell1.value
    BdBrine3Data.append(BdBrine3)

dimensions = sheet5["W13":"W67"]
for (cell1,) in dimensions:
    BdCO2_3 = cell1.value
    BdCO2_3Data.append(BdCO2_3)

dimensions = sheet5["W68":"W73"]
for (cell1,) in dimensions:
    BdIMB3 = cell1.value
    BdIMB3Data.append(BdIMB3) 
    
dimensions = sheet5["Z74":"Z83"]
for (cell1,) in dimensions:
    BdIMB3 = cell1.value
    BdIMB3Data.append(BdIMB3)  
    
BdBrine1AVG = mean(BdBrine1Data)
BdBrine2AVG = mean(BdBrine2Data)
BdBrine3AVG = mean(BdBrine3Data)

BdCO2_1AVG = mean(BdCO2_1Data)
BdCO2_2AVG = mean(BdCO2_2Data)
BdCO2_3AVG = mean(BdCO2_3Data)

BdIMB1AVG = mean(BdIMB1Data)
BdIMB2AVG = mean(BdIMB2Data)
BdIMB3AVG = mean(BdIMB3Data)

BdBrine = []
BdCO2 = []
BdIMB = []

BdBrine.append(BdBrine1AVG)
BdBrine.append(BdBrine2AVG)
BdBrine.append(BdBrine3AVG)

BdCO2.append(BdCO2_1AVG)
BdCO2.append(BdCO2_2AVG)
BdCO2.append(BdCO2_3AVG)

BdIMB.append(BdIMB1AVG)
BdIMB.append(BdIMB2AVG)
BdIMB.append(BdIMB3AVG)    

EMBrine = []
EMCO2 = []
EMIMB = []

    
for i in range(len(BdBrine)):
    EM = BdBrine[i]*((VpBrine[i]**2)-((4/3)*(VsBrine[i]**2)))
    EMBrine.append(EM)

for i in range(len(BdCO2)):
    EM = BdCO2[i]*((VpCO2[i]**2)-((4/3)*(VsCO2[i]**2)))
    EMCO2.append(EM)
    
for i in range(len(BdIMB)):
    EM = BdIMB[i]*((VpIMB[i]**2)-((4/3)*(VsIMB[i]**2)))
    EMIMB.append(EM)


# Plotting Bar Chart of Darcy velocity between samples
"""
width = 0.25
samples = ['Sample 1', 'Sample 2', 'Sample 3']
x = np.arange(len(samples))

plt.bar(x - width, brineDVData, width, label = 'Brine', color = '#D2FBC1')
plt.bar(x, CO2DVData, width, label = 'CO$_2$', color = '#FFFFC5')
plt.bar(x + width, IMBDVData, width, label = 'Brine-IMB', color = '#BFBFBF')

plt.xticks(x, samples, fontweight = 'bold', fontsize = 14)
plt.ylabel('Darcy Velocity (m/s)', fontweight = 'bold', fontsize = 14)
plt.legend(bbox_to_anchor=(1.05, 1), loc='upper left', prop = {'weight' : 'bold', 'size' : 14})
plt.tight_layout()
plt.show()
"""

"""

UNUSED 


# Plotting Bar Chart of permeability vs porosity of each sample

plt.plot(Perm, Porosity)
plt.title('Relative Permeability vs Porosity')
plt.ylabel('Porosity')
plt.xlabel('Permeability (mD)')
plt.show()

#Plotting permeability vs grain size

plt.plot(Perm, S)
plt.title('Permeability vs Grain size')
plt.ylabel('Grain size')
plt.xlabel('Permeability')
plt.show()

"""

#Plotting Reynolds number vs Darcy Velocity

plt.scatter(brineDVData, ReBrineData, label = 'Brine')
plt.scatter(CO2DVData, ReCO2Data, label = 'CO$_2$')
plt.scatter(IMBDVData, ReIMBData, label = 'Brine-IMB')

plt.xlabel('Darcy Velocity (m/s)', fontweight = 'bold', fontsize = 14)
plt.ylabel('Reynolds Number', fontweight = 'bold', fontsize = 14)

plt.legend()
plt.grid(alpha = 0.3)
plt.tight_layout()
plt.show()



#Plotting Elastic Moduili vs Average Wave Velocity

WVBrine = []
WVCO2 = []
WVIMB = []

for i in range(len(VpBrine)):
    WVBrine.append((VpBrine[i]+VsBrine[i])/2)
    WVCO2.append((VpCO2[i]+VsCO2[i])/2)
    WVIMB.append((VpIMB[i]+VsIMB[i])/2)

plt.scatter(EMBrine, WVBrine, label = 'Brine')
plt.scatter(EMCO2, WVCO2, label = 'CO$_2$')
plt.scatter(EMIMB, WVIMB, label = 'Brine-IMB')

plt.xlabel('Elastic Modulus (Nms$^-2$)', fontweight = 'bold', fontsize = 14)
plt.ylabel('Wave Velocity (ms$^-1$)', fontweight = 'bold', fontsize = 14)

#add trendline to wave velocity
#Trendlines not extrapolated as only 3 data points so not reliable

# Brine trendline
m_b, b_b = np.polyfit(EMBrine, WVBrine, 1)
x_line = np.linspace(min(EMBrine), max(EMBrine), 100)
plt.plot(x_line, m_b * x_line + b_b)

# CO2 trendline
m_c, b_c = np.polyfit(EMCO2, WVCO2, 1)
x_line = np.linspace(min(EMCO2), max(EMCO2), 100)
plt.plot(x_line, m_c * x_line + b_c)

# IMB trendline
m_i, b_i = np.polyfit(EMIMB, WVIMB, 1)
x_line = np.linspace(min(EMIMB), max(EMIMB), 100)
plt.plot(x_line, m_i * x_line + b_i)

plt.legend()
plt.grid(alpha = 0.3)
plt.tight_layout()
plt.show()


#Plotting tortuosity vs permeability for sample 1 and 3

LogPerm = []

for i  in range(len(Perm)):
    LogPerm.append(np.log10(Perm[i]))
    
labels = ['Sample 1', 'Sample 2', 'Sample 3']
colours = ['#D2FBC1', '#FFFFC5', '#BFBFBF']
for i in range(len(LogPerm)):
    plt.scatter(Tortuosity[i], LogPerm[i], label = labels[i], color = colours[i])

plt.xlabel('Tortuosity', fontweight = 'bold', fontsize = 14)
plt.ylabel('Log(Permeability)', fontweight = 'bold', fontsize = 14)

plt.legend()
plt.grid(alpha = 0.3)
plt.tight_layout()
plt.show()

#pie chart of each sample, clay% porosity% sand%

#sample 1

solid1 = (1 - Porosity[0])*100
clay1 = (0.08*solid1)
quartz1 = (0.808*solid1)
Kfds1 = (0.039*solid1)
Nafds1 = (0.072*solid1)

sizes1 = [quartz1, Kfds1, Nafds1, clay1, Porosity[0]*100]
Label1 = ["Quartz 62.85%", "Potassium Feldspar 3.03%", "Sodium Feldspar 5.60%", "Clay 6.22%", f"Porous Space {Porosity[0]*100}%"]

plt.pie(sizes1, labels = Label1)
plt.show()

#Sample 2

solid2 = (1 - Porosity[1])*100
clay2 = (0.043*solid2)
quartz2 = (0.826*solid2)
Kfds2 = (0.065*solid2)
Nafds2 = (0.065*solid2)

sizes2 = [quartz2, Kfds2, Nafds2, clay2, Porosity[1]*100]
Label2 = ["Quartz 59.39%", "Potassium Feldspar 4.67%", "Sodium Feldspar 4.67%", "Clay 3.09%", f"Porous Space {Porosity[1]*100}%"]

plt.pie(sizes2, labels = Label2)
plt.show()

#Sample 3

solid3 = (1 - Porosity[2])*100
clay3 = (0.101*solid3)
quartz3 = (0.791*solid3)
Kfds3 = (0.032*solid3)
Nafds3 = (0.076*solid3)

sizes3 = [quartz3, Kfds3, Nafds3, clay3, Porosity[2]*100]
Label3 = ["Quartz 61.82%", "Potassium Feldspar 2.50%", "Sodium Feldspar 5.94%", "Clay 7.89%", f"Porous Space {Porosity[2]*100}%"]

plt.pie(sizes3, labels = Label3)
plt.show()









