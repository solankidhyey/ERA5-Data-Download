import os
from multiprocessing import Pool
import cdsapi
import calendar
import numpy as np

def download_era5_data(date_tuple):
    """Downloads ERA5 data for a specific (year, month, day), skipping existing files."""
    y, m, d = date_tuple
    months = list(calendar.month_abbr)[1:]
    
    target = f'ERA5_DailyMean_sp_{y}_{months[m-1]}_{d}.nc'
    
    # Skip if the file already exists
    if os.path.exists(target):
        print(f"Skipping {target} (already exists)")
        return

    dataset = "derived-era5-pressure-levels-daily-statistics"
    request = {
        "product_type": "reanalysis",
        "variable": ["surface_pressure"],
        "year": str(y),
        "month": [str(m)],
        "day": [str(d)],
        "daily_statistic": "daily_mean",
        "time_zone": "utc+00:00",
        "frequency": "1_hourly",
        "data_format": "netcdf"
    }

    client = cdsapi.Client()
    print(f"Downloading: {target}")
    client.retrieve(dataset, request, target)
    print(f"Completed: {target}")

if __name__ == "__main__":
    date_list = [
        (y, m, d)
        for y in np.arange(1990, 1999)
        for m in np.arange(6, 10)
        for d in np.arange(1, calendar.monthrange(y, m)[1] + 1)
    ]

    num_processes = 5  # Adjust as needed
    with Pool(num_processes) as p:
        for _ in p.imap_unordered(download_era5_data, sorted(date_list)):
            pass  # This ensures processing in sorted order
