# analysis.py
# Interactive Data Analysis with Marimo
# Author: Ekank Gaurishankar Patli
# Email: 24f1001581@ds.study.iitm.ac.in

import marimo as mo

# Cell 1: Import libraries and load dataset
# ------------------------------------------
# Data flow: This cell creates the dataset used in later analysis.
import numpy as np
import pandas as pd

x = np.linspace(0, 10, 100)
y = 2 * x + np.random.normal(0, 2, size=100)
df = pd.DataFrame({"x": x, "y": y})

# Cell 2: Interactive slider for filtering
# ------------------------------------------
# Data flow: The slider value will be used to filter dataset size.
slider = mo.ui.slider(10, 100, value=50)

# Cell 3: Derived variable depending on slider
# ---------------------------------------------
# Data flow: Subset of dataframe depends on slider.value
subset = df.head(slider.value)

# Cell 4: Dynamic Markdown output
# --------------------------------
# Data flow: Markdown reflects slider and dataset statistics
mo.md(
    f"""
### 📊 Interactive Data Analysis
- Currently displaying **{slider.value}** rows
- Mean of y: **{subset['y'].mean():.2f}**
- Mean of x: **{subset['x'].mean():.2f}**

{"🟢" * (slider.value // 10)}
"""
)

# Cell 5: Display interactive table
# ----------------------------------
subset
