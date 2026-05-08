import os
import calendar
import cdsapi
import concurrent.futures

def download_era5_data(date_tuple):
    
    y, m, d = date_tuple
    months = list(calendar.month_abbr)[1:]

    target = f'ERA5_DailyMean_geopot_{y}_{months[m-1]}_{d}.nc'

    # Skip if the file already exists
    if os.path.exists(target):
        print(f"Skipping {target} (already exists)")
        return

    dataset = "derived-era5-pressure-levels-daily-statistics"
    request = {
        "product_type": "reanalysis",
        "variable": ["geopotential"],
        "year": str(y),
        "month": [str(m)],
        "day": [str(d)],
        "pressure_level": [
            "100", "125", "150", "175", "200", "225", "250",
            "300", "350", "400", "450", "500", "550", "600",
            "650", "700", "750", "775", "800", "825", "850",
            "875", "900", "925", "950", "975", "1000"
        ],
        "daily_statistic": "daily_mean",
        "time_zone": "utc+00:00",
        "frequency": "1_hourly",
        "data_format": "netcdf"
    }

    client = cdsapi.Client()
    print(f"Downloading: {target}")
    try:
        client.retrieve(dataset, request, target)
        print(f"Completed: {target}")
    except Exception as e:
        print(f"Failed: {target} | Error: {e}")

if __name__ == "__main__":
    date_list = [
        (y, m, d)
        for y in range(2011, 2015)
        for m in [6, 7, 8, 9]  
        for d in range(1, calendar.monthrange(y, m)[1] + 1)
    ]

    num_threads = 5  
    with concurrent.futures.ThreadPoolExecutor(max_workers=num_threads) as executor:
        executor.map(download_era5_data, sorted(date_list))
