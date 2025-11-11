# Made by Joshua Congreve

from numba import jit
from PyQt6.QtWidgets import QApplication, QMainWindow, QPushButton, QLabel, QGridLayout, QWidget, QSpinBox, QDoubleSpinBox, QFileDialog, QCheckBox, QLineEdit, QComboBox
from PyQt6.QtGui import QIcon
import matplotlib.pyplot as plt
from matplotlib import colormaps
import numpy as np
import time
import sys
import json

global fractalParameters
global saveFile
global fileName
global fileDir
global imageTitle
global colourScheme
global realAxis
global imagAxis

fractalParameters = {
  "Agreement": 1,
  "Created": False,
  "Iterations": 50,
  "Real Exponent Check": 1,
  "Imaginary Exponent Check": 1,
  "Resultant Check": 4,
  "Total Multiplier": 1,
  "Eigth Term Multiplier": 1,
  "Seventh Term Multiplier": 0,
  "Sixth Term Multiplier": 0,
  "Fifth Term Multiplier": 0,
  "Fourth Term Multiplier": 0,
  "Third Term Multiplier": 0,
  "Second Term Multiplier": 0,
  "First Term Multiplier": 0,
  "Constant Term": -1,
  "Real Axis Lower Bound": -5,
  "Real Axis Upper Bound": 5,
  "Imaginary Axis Lower Bound": -5,
  "Imaginary Axis Upper Bound": 5,
  "Image Title": "Title",
  "Colour Scheme": "magma"
}

# Load Config File
try:
  with open("settings.config", "r") as file:
    fractalParameters = json.load(file)
    print("Settings loaded from settings.config")
except:
  print("settings.config not found")

# File Creation Agreement
if (fractalParameters["Agreement"] == 1):
  print("This program will create a file called settings.config inside of the same directory. This is to preserve settings inbetween program executions (This will show up everytime if denied, sorry)")
  fractalParameters["Agreement"] = input("Enter 'n' to prevent any file creation, otherwise enter anything else ")

# Create Default Config
if (fractalParameters["Created"] == False and fractalParameters["Agreement"] != "n"):
  fractalParameters["Created"] = True
  try:
    with open("settings.config", "w") as file:
      file.write(json.dumps(fractalParameters, indent=2))
      print("Default settings written to settings.config")
  except:
    print("Failed to write defaults to settings.config")

saveFile = False
fileName = ""
fileDir = ""

# 320 lines of GUI Code
class MainWindow(QMainWindow):
  global saveFile
  global fileName
  global fileDir
  global fractalParameters
  def __init__(self):
    super().__init__()

    self.setWindowTitle("Fractal Generator")

    self.iterationsLabel = QLabel("Iterations: ")
    self.iterationsInput = QSpinBox()
    self.iterationsInput.setRange(1,1000)
    self.iterationsInput.setValue(fractalParameters["Iterations"])
    self.iterationsInput.valueChanged.connect(self.iterationsChanged)

    self.realExponentCheckLabel = QLabel("Real Exponent Check: ")
    self.realExponentCheckInput = QDoubleSpinBox()
    self.realExponentCheckInput.setSingleStep(1)
    self.realExponentCheckInput.setValue(fractalParameters["Real Exponent Check"])
    self.realExponentCheckInput.valueChanged.connect(self.realExponentChanged)

    self.imagExponentCheckLabel = QLabel("Imaginary Exponent Check: ")
    self.imagExponentCheckInput = QDoubleSpinBox()
    self.imagExponentCheckInput.setSingleStep(1)
    self.imagExponentCheckInput.setValue(fractalParameters["Imaginary Exponent Check"])
    self.imagExponentCheckInput.valueChanged.connect(self.imagExponentChanged)

    self.resultantCheckLabel = QLabel("Resultant Check: ")
    self.resultantCheckInput = QDoubleSpinBox()
    self.resultantCheckInput.setMinimum(0)
    self.resultantCheckInput.setSingleStep(1)
    self.resultantCheckInput.setValue(fractalParameters["Resultant Check"])
    self.resultantCheckInput.valueChanged.connect(self.resultantCheckChanged)

    self.totalMultiplierLabel = QLabel("Total Multiplier: ")
    self.totalMultiplierInput = QDoubleSpinBox()
    self.totalMultiplierInput.setMinimum(-1e100)
    self.totalMultiplierInput.setSingleStep(1)
    self.totalMultiplierInput.setValue(fractalParameters["Total Multiplier"])
    self.totalMultiplierInput.valueChanged.connect(self.totalMultiplierChanged)

    self.eigthMultiplierLabel = QLabel("Eigth Term Multiplier: ")
    self.eigthMultiplierInput = QDoubleSpinBox()
    self.eigthMultiplierInput.setMinimum(-1e100)
    self.eigthMultiplierInput.setSingleStep(1)
    self.eigthMultiplierInput.setValue(fractalParameters["Eigth Term Multiplier"])
    self.eigthMultiplierInput.valueChanged.connect(self.eigthMultiplierChanged)

    self.seventhMultiplierLabel = QLabel("Seventh Term Multiplier: ")
    self.seventhMultiplierInput = QDoubleSpinBox()
    self.seventhMultiplierInput.setMinimum(-1e100)
    self.seventhMultiplierInput.setSingleStep(1)
    self.seventhMultiplierInput.setValue(fractalParameters["Seventh Term Multiplier"])
    self.seventhMultiplierInput.valueChanged.connect(self.seventhMultiplierChanged)

    self.sixthMultiplierLabel = QLabel("Sixth Term Multiplier: ")
    self.sixthMultiplierInput = QDoubleSpinBox()
    self.sixthMultiplierInput.setMinimum(-1e100)
    self.sixthMultiplierInput.setSingleStep(1)
    self.sixthMultiplierInput.setValue(fractalParameters["Sixth Term Multiplier"])
    self.sixthMultiplierInput.valueChanged.connect(self.sixthMultiplierChanged)

    self.fifthMultiplierLabel = QLabel("Fifth Term Multiplier: ")
    self.fifthMultiplierInput = QDoubleSpinBox()
    self.fifthMultiplierInput.setMinimum(-1e100)
    self.fifthMultiplierInput.setSingleStep(1)
    self.fifthMultiplierInput.setValue(fractalParameters["Fifth Term Multiplier"])
    self.fifthMultiplierInput.valueChanged.connect(self.fifthMultiplierChanged)

    self.fourthMultiplierLabel = QLabel("Fourth Term Multiplier: ")
    self.fourthMultiplierInput = QDoubleSpinBox()
    self.fourthMultiplierInput.setMinimum(-1e100)
    self.fourthMultiplierInput.setSingleStep(1)
    self.fourthMultiplierInput.setValue(fractalParameters["Fourth Term Multiplier"])
    self.fourthMultiplierInput.valueChanged.connect(self.fourthMultiplierChanged)

    self.thirdMultiplierLabel = QLabel("Third Term Multiplier: ")
    self.thirdMultiplierInput = QDoubleSpinBox()
    self.thirdMultiplierInput.setMinimum(-1e100)
    self.thirdMultiplierInput.setSingleStep(1)
    self.thirdMultiplierInput.setValue(fractalParameters["Third Term Multiplier"])
    self.thirdMultiplierInput.valueChanged.connect(self.thirdMultiplierChanged)

    self.secondMultiplierLabel = QLabel("Second Term Multiplier: ")
    self.secondMultiplierInput = QDoubleSpinBox()
    self.secondMultiplierInput.setMinimum(-1e100)
    self.secondMultiplierInput.setSingleStep(1)
    self.secondMultiplierInput.setValue(fractalParameters["Second Term Multiplier"])
    self.secondMultiplierInput.valueChanged.connect(self.secondMultiplierChanged)

    self.firstMultiplierLabel = QLabel("First Term Multiplier: ")
    self.firstMultiplierInput = QDoubleSpinBox()
    self.firstMultiplierInput.setMinimum(-1e100)
    self.firstMultiplierInput.setSingleStep(1)
    self.firstMultiplierInput.setValue(fractalParameters["First Term Multiplier"])
    self.firstMultiplierInput.valueChanged.connect(self.firstMultiplierChanged)

    self.constantLabel = QLabel("Constant Term: ")
    self.constantInput = QDoubleSpinBox()
    self.constantInput.setMinimum(-1e100)
    self.constantInput.setSingleStep(1)
    self.constantInput.setValue(fractalParameters["Constant Term"])
    self.constantInput.valueChanged.connect(self.constantTermChanged)

    self.titleLabel = QLabel("Image Title: ")
    self.titleInput = QLineEdit()
    self.titleInput.setText(fractalParameters["Image Title"])
    self.titleInput.textChanged.connect(self.titleChanged)

    self.graphBoundsLabel = QLabel("Graph Bounds")

    self.realAxisLowerBound = QDoubleSpinBox()
    self.realAxisLowerBound.setMinimum(-1e100)
    self.realAxisLowerBound.setSingleStep(1)
    self.realAxisLowerBound.setValue(fractalParameters["Real Axis Lower Bound"])
    self.realAxisLowerBound.valueChanged.connect(self.realAxisLowerBoundChanged)

    self.realAxisBoundsLabel = QLabel("Real Axis Bounds")
    self.realAxisUpperBound = QDoubleSpinBox()
    self.realAxisUpperBound.setMinimum(-1e100)
    self.realAxisUpperBound.setSingleStep(1)
    self.realAxisUpperBound.setValue(fractalParameters["Real Axis Upper Bound"])
    self.realAxisUpperBound.valueChanged.connect(self.realAxisUpperBoundChanged)

    self.imagAxisBoundsLabel = QLabel("Imaginary Axis Bounds")
    self.imagAxisLowerBound = QDoubleSpinBox()
    self.imagAxisLowerBound.setMinimum(-1e100)
    self.imagAxisLowerBound.setSingleStep(1)
    self.imagAxisLowerBound.setValue(fractalParameters["Imaginary Axis Lower Bound"])
    self.imagAxisLowerBound.valueChanged.connect(self.imagAxisLowerBoundChanged)

    self.imagAxisUpperBound = QDoubleSpinBox()
    self.imagAxisUpperBound.setMinimum(-1e100)
    self.imagAxisUpperBound.setSingleStep(1)
    self.imagAxisUpperBound.setValue(fractalParameters["Imaginary Axis Upper Bound"])
    self.imagAxisUpperBound.valueChanged.connect(self.imagAxisUpperBoundChanged)

    self.colourSchemeLabel = QLabel("Colour Scheme")
    self.colourSchemeInput = QComboBox()
    self.colourSchemeInput.addItems(colormaps)
    self.colourSchemeInput.setCurrentText(fractalParameters["Colour Scheme"])
    self.colourSchemeInput.currentTextChanged.connect(self.colourSchemeChanged)

    self.saveInput = QCheckBox(text="Save as image?")
    self.saveInput.stateChanged.connect(self.saveInputChanged)
    self.saveNameLabel = QLabel("Image name: ")
    self.saveName = QLineEdit()
    self.saveName.textChanged.connect(self.saveNameChanged)
    self.saveFileLabel = QLabel("Selects the folder you are in")
    self.saveFileLocation = QFileDialog()
    self.saveFileLocation.setFileMode(QFileDialog.FileMode.Directory)
    self.saveFileLocation.directoryEntered.connect(self.saveFileLocationChanged)

    self.generateButton = QPushButton("Generate")
    self.generateButton.setFixedHeight(50)
    self.generateButton.pressed.connect(self.generate)

    layout = QGridLayout()
    layout.addWidget(self.iterationsLabel, 0, 0)
    layout.addWidget(self.iterationsInput, 0, 1)
    layout.addWidget(self.realExponentCheckLabel, 1, 0)
    layout.addWidget(self.realExponentCheckInput, 1, 1)
    layout.addWidget(self.imagExponentCheckLabel, 2, 0)
    layout.addWidget(self.imagExponentCheckInput, 2, 1)
    layout.addWidget(self.resultantCheckLabel, 3, 0)
    layout.addWidget(self.resultantCheckInput, 3, 1)
    layout.addWidget(self.totalMultiplierLabel, 4, 0)
    layout.addWidget(self.totalMultiplierInput, 4, 1)
    layout.addWidget(self.eigthMultiplierLabel, 5, 0)
    layout.addWidget(self.eigthMultiplierInput, 5, 1)
    layout.addWidget(self.seventhMultiplierLabel, 6, 0)
    layout.addWidget(self.seventhMultiplierInput, 6, 1)
    layout.addWidget(self.sixthMultiplierLabel, 7, 0)
    layout.addWidget(self.sixthMultiplierInput, 7, 1)
    layout.addWidget(self.fifthMultiplierLabel, 8, 0)
    layout.addWidget(self.fifthMultiplierInput, 8, 1)
    layout.addWidget(self.fourthMultiplierLabel, 9, 0)
    layout.addWidget(self.fourthMultiplierInput, 9, 1)
    layout.addWidget(self.thirdMultiplierLabel, 10, 0)
    layout.addWidget(self.thirdMultiplierInput, 10, 1)
    layout.addWidget(self.secondMultiplierLabel, 11, 0)
    layout.addWidget(self.secondMultiplierInput, 11, 1)
    layout.addWidget(self.firstMultiplierLabel, 12, 0)
    layout.addWidget(self.firstMultiplierInput, 12, 1)
    layout.addWidget(self.constantLabel, 13, 0)
    layout.addWidget(self.constantInput, 13, 1)
    layout.addWidget(self.titleLabel, 14, 0)
    layout.addWidget(self.titleInput, 14, 1)
    layout.addWidget(self.graphBoundsLabel, 15, 0)
    layout.addWidget(self.realAxisBoundsLabel, 16, 0)
    layout.addWidget(self.realAxisLowerBound, 17, 0)
    layout.addWidget(self.realAxisUpperBound, 17, 1)
    layout.addWidget(self.imagAxisBoundsLabel, 18, 0)
    layout.addWidget(self.imagAxisLowerBound, 19, 0)
    layout.addWidget(self.imagAxisUpperBound, 19, 1)
    layout.addWidget(self.colourSchemeLabel, 20, 0)
    layout.addWidget(self.colourSchemeInput, 20, 1)
    layout.addWidget(self.saveInput, 22, 0)
    layout.addWidget(self.saveNameLabel, 23, 0)
    layout.addWidget(self.saveName, 23, 1)
    layout.addWidget(self.saveFileLabel, 24, 0)
    layout.addWidget(self.saveFileLocation, 25, 0)
    layout.addWidget(self.generateButton, 26, 0)

    container = QWidget()
    container.setLayout(layout)

    self.setCentralWidget(container)

    self.showMaximized()
    self.setWindowIcon(QIcon("C:/Windows/System32/@WindowsHelloFaceToastIcon.png"))

  def iterationsChanged(self, value):
    global fractalParameters
    fractalParameters["Iterations"] = value
  
  def realExponentChanged(self, value):
    global fractalParameters
    fractalParameters["Real Exponent Check"] = value
  
  def imagExponentChanged(self, value):
    global fractalParameters
    fractalParameters["Imaginary Exponent Check"] = value
  
  def resultantCheckChanged(self, value):
    global fractalParameters
    fractalParameters["Resultant Check"] = value
  
  def totalMultiplierChanged(self, value):
    global fractalParameters
    fractalParameters["Total Multiplier"] = value
  
  def eigthMultiplierChanged(self, value):
    global fractalParameters
    fractalParameters["Eigth Term Multiplier"] = value
  
  def seventhMultiplierChanged(self, value):
    global fractalParameters
    fractalParameters["Seventh Term Multiplier"] = value
  
  def sixthMultiplierChanged(self, value):
    global fractalParameters
    fractalParameters["Sixth Term Multiplier"] = value
  
  def fifthMultiplierChanged(self, value):
    global fractalParameters
    fractalParameters["Fifth Term Multiplier"] = value
  
  def fourthMultiplierChanged(self, value):
    global fractalParameters
    fractalParameters["Fourth Term Multiplier"] = value
  
  def thirdMultiplierChanged(self, value):
    global fractalParameters
    fractalParameters["Third Term Multiplier"] = value
  
  def secondMultiplierChanged(self, value):
    global fractalParameters
    fractalParameters["Second Term Multiplier"] = value
  
  def firstMultiplierChanged(self, value):
    global fractalParameters
    fractalParameters["First Term Multiplier"] = value
  
  def constantTermChanged(self, value):
    global fractalParameters
    fractalParameters["Constant Term"] = value
  
  def titleChanged(self, value):
    global fractalParameters
    fractalParameters["Image Title"] = value
  
  def realAxisLowerBoundChanged(self, value):
    global fractalParameters
    fractalParameters["Real Axis Lower Bound"] = value
  
  def realAxisUpperBoundChanged(self, value):
    global fractalParameters
    fractalParameters["Real Axis Upper Bound"] = value
  
  def imagAxisLowerBoundChanged(self, value):
    global fractalParameters
    fractalParameters["Imaginary Axis Lower Bound"] = value
  
  def imagAxisUpperBoundChanged(self, value):
    global fractalParameters
    fractalParameters["Imaginary Axis Upper Bound"] = value
  
  def colourSchemeChanged(self, value):
    global fractalParameters
    fractalParameters["Colour Scheme"] = value
  
  def saveInputChanged(self):
    global saveFile
    if (self.saveInput.isChecked()):
      saveFile = True
    else:
      saveFile = False
  
  def saveNameChanged(self, value):
    global fileName
    fileName = value
  
  def saveFileLocationChanged(self, value):
    global fileDir
    fileDir = value

  def generate(self):
    if (fractalParameters["Agreement"] != "n"):
      try:
        with open("settings.config", "w") as file:
          file.write(json.dumps(fractalParameters, indent=2))
          print("Settings written to settings.config")
      except:
        print("Failed to write")
    self.close()

app = QApplication(sys.argv)

window = MainWindow()
window.show()

app.exec()

startTime = time.time()

# Fractal Generation Function
@jit
def fractal(
  real: float,
  imaginary: float,
  iter: int,
  realExponentCheck: float,
  imagExponentCheck: float,
  resultantCheck: float,
  multiplier: float,
  eigthMultiple: float,
  seventhMultiple: float,
  sixthMultiple: float,
  fifthMultiple: float,
  fourthMultiple: float,
  thirdMultiple: float,
  secondMultiple: float,
  firstMultiple: float,
  constant: float
  ):
  c = complex(real, imaginary)
  z = 1.0j

  for i in range(iter):
    '''
    z = z - ac * f(z)/f'(z) + c

    f(z) = dz^8 + ez^7 + fz^6 + gz^5 + hz^4 + jz^3 + kz^2 + lz + m
    '''
    z = (z - (multiplier * c * ((eigthMultiple * (z ** 8)) + (seventhMultiple * (z ** 7)) + (sixthMultiple * (z ** 6)) + (fifthMultiple * (z ** 5)) + (fourthMultiple * (z ** 4)) + (thirdMultiple * (z ** 3)) + (secondMultiple * (z ** 2)) + (firstMultiple * z)) + constant) /
         ((eigthMultiple * 8 * (z ** 7)) + (seventhMultiple * 7 * (z ** 6)) + (sixthMultiple * 6 * (z ** 5)) + (fifthMultiple * 5 * (z ** 4)) + (fourthMultiple * 4 * (z ** 3)) + (thirdMultiple * 3 * (z ** 2)) + (secondMultiple * 2 * z) + firstMultiple) + c)
    if (z.real ** realExponentCheck + z.imag ** imagExponentCheck) >= resultantCheck:
      return i

  return iter

# Image Resolution
columns = 2000
rows = 2000

pixels = np.zeros([columns,rows])

# Create Fractal Points
for row, real in enumerate(np.linspace(fractalParameters["Real Axis Lower Bound"], fractalParameters["Real Axis Upper Bound"], num=rows)):
  for column, imag in enumerate(np.linspace(fractalParameters["Imaginary Axis Lower Bound"], fractalParameters["Imaginary Axis Upper Bound"], num=columns)):
    pixels[row, column] = fractal(
      real,
      imag,
      fractalParameters["Iterations"],
      fractalParameters["Real Exponent Check"],
      fractalParameters["Imaginary Exponent Check"],
      fractalParameters["Resultant Check"],
      fractalParameters["Total Multiplier"],
      fractalParameters["Eigth Term Multiplier"],
      fractalParameters["Seventh Term Multiplier"],
      fractalParameters["Sixth Term Multiplier"],
      fractalParameters["Fifth Term Multiplier"],
      fractalParameters["Fourth Term Multiplier"],
      fractalParameters["Third Term Multiplier"],
      fractalParameters["Second Term Multiplier"],
      fractalParameters["First Term Multiplier"],
      fractalParameters["Constant Term"]
    )

# Plot the fractal
plt.figure(dpi=200)
plt.imshow(pixels.T, cmap=colormaps[fractalParameters["Colour Scheme"]], interpolation="bilinear", extent=[fractalParameters["Real Axis Lower Bound"], fractalParameters["Real Axis Upper Bound"], fractalParameters["Imaginary Axis Lower Bound"], fractalParameters["Imaginary Axis Upper Bound"]])
plt.title(f"{fractalParameters["Image Title"]}")

# Save Image to PC Automatically
if (saveFile):
  plt.savefig(f"{fileDir}/{fileName}.png")
  print(f"{fileDir}/{fileName}.png")

endTime = time.time()
print(f"Time elapsed: {endTime - startTime}")

plt.show()