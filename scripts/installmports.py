import subprocess
import sys


def install_numpy():
    subprocess.run([sys.executable, "-m", "pip", "install", "numpy"], check=True)

def install_pandas():
    subprocess.run([sys.executable, "-m", "pip", "install", "pandas"], check=True)

def install_matplot():
    subprocess.run([sys.executable, "-m", "pip", "install", "matplotlib"], check=True)

def install_scikit():
    subprocess.run([sys.executable, "-m", "pip", "install", "scikit-learn"], check=True)
#if you want to redo the plots

#def install_cartopy():
#    subprocess.run([sys.executable, "-m", "pip", "install", "cartopy"], check=True)




if __name__ == "__main__":
    try:
        import numpy as np
        import pandas as pd
        import matplotlib as plt
        from sklearn.compose import ColumnTransformer
        from sklearn.preprocessing import OneHotEncoder, StandardScaler
        from sklearn.pipeline import Pipeline
        from sklearn.dummy import DummyRegressor, DummyClassifier
        from sklearn.linear_model import Ridge, LogisticRegression
        from sklearn.ensemble import RandomForestRegressor, RandomForestClassifier
        from sklearn.metrics import (mean_absolute_error, root_mean_squared_error, r2_score, accuracy_score, f1_score, roc_auc_score)
        #import cartopy.crs as ccrs
        #import cartopy.feature as cfeature

    except ImportError:
        install_numpy()
        import numpy as np
        install_pandas()
        import pandas as pd
        install_matplot()
        import matplotlib as plt
        install_scikit()
        from sklearn.compose import ColumnTransformer
        from sklearn.preprocessing import OneHotEncoder, StandardScaler
        from sklearn.pipeline import Pipeline
        from sklearn.dummy import DummyRegressor, DummyClassifier
        from sklearn.linear_model import Ridge, LogisticRegression
        from sklearn.ensemble import RandomForestRegressor, RandomForestClassifier
        from sklearn.metrics import (mean_absolute_error, root_mean_squared_error, r2_score, accuracy_score, f1_score, roc_auc_score)
        #install_cartopy()
        #import cartopy.crs as ccrs
        #import cartopy.feature as cfeature

