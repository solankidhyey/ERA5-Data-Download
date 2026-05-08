# # ERA5_DailyMean_geopot_2010_Jul_9.nc
# geopot_dir = '/scratch/akshayan/dhyeys/ERA5_QGw/Geopotential/JJAS'

# # ERA5_DailyMean_temp_2005_Jul_4.nc
# temp_dir = '/scratch/akshayan/dhyeys/ERA5_QGw/Temperature/JJAS'

# # ERA5_DailyMean_w_2010_Jul_5.nc 
# omega_dir = '/scratch/akshayan/dhyeys/ERA5_QGw/Vertical_Velocity/JJAS'

# # ERA5_DailyMean_sp_2010_Jul_5.nc 
# sp_dir = '/scratch/akshayan/dhyeys/ERA5_QGw/Surface_Pressure'

import os
import xarray as xr

start_year = 2011
end_year = 2015

file_patterns = {
    'geopot': {
        'dir': '/scratch/akshayan/dhyeys/ERA5_QGw/Geopotential/JJAS',
        'prefix': 'ERA5_DailyMean_geopot_',
    },
    'temp': {
        'dir': '/scratch/akshayan/dhyeys/ERA5_QGw/Temperature/JJAS',
        'prefix': 'ERA5_DailyMean_temp_',
    },
    'omega': {
        'dir': '/scratch/akshayan/dhyeys/ERA5_QGw/Vertical_Velocity/JJAS',
        'prefix': 'ERA5_DailyMean_w_',
    },
    'sp': {
        'dir': '/scratch/akshayan/dhyeys/ERA5_QGw/Surface_Pressure',
        'prefix': 'ERA5_DailyMean_sp_',
    },
}

# Loop through each variable type
for var, info in file_patterns.items():
    directory = info['dir']
    prefix = info['prefix']
    
    if not os.path.exists(directory):
        print(f"Directory does not exist: {directory}")
        continue

    # List all files in the directory
    files = os.listdir(directory)

    for filename in files:
        if filename.endswith('.nc') and filename.startswith(prefix):
            try:
                # Extract year from filename
                year = int(filename.split('_')[3])
            except (IndexError, ValueError):
                print(f"Could not extract year from: {filename}")
                continue
            
            # Check if file is in the specified year range
            if start_year <= year <= end_year:
                filepath = os.path.join(directory, filename)
                try:
                    ds = xr.open_dataset(filepath)
                    ds.close()
                except Exception as e:
                    #print(f"Failed to open: {filepath}\n  Error: {e}")
                    print(filename)
