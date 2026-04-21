import matplotlib.pyplot as plt
import pandas as pd

eps = pd.read_excel("principalEps.xlsx")
clasificacionPorRegimen= eps.groupby("regimen").size()
print(clasificacionPorRegimen)