import xarray as xr
import numpy as np
import pandas as pd

# Creating fake data to validate the pipiline
time = pd.date_range("2020-01-01", periods=10, freq="D")
latitude = np.random.uniform(-90, 90, size=10)
longitude = np.random.uniform(-180, 180, size=10)
temperature = np.random.uniform(0, 30, size=10)   # degrees Celsius
salinity = np.random.uniform(30, 40, size=10)     # PSU (Practical Salinity Units)

# Build dataset
ds = xr.Dataset(
    {
        "temperature": (["time"], temperature),
        "salinity": (["time"], salinity),
        "latitude": (["time"], latitude),
        "longitude": (["time"], longitude),
    },
    coords={"time": time},
)

# Save as NetCDF
ds.to_netcdf("argo_data.nc")
print("Sample argo_data.nc file created!")
