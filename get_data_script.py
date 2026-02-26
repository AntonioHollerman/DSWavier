import gdown
import os

# The folder ID from your URL
folder_id = '14sZM31Nfko1_jyLjAe-INVWwBjNgYh6K'
url = f'https://drive.google.com/drive/folders/{folder_id}'

# Define where you want to save the data
output_dir = 'RawData'

# Create the directory if it doesn't exist (using the method we discussed)
if not os.path.exists(output_dir):
    os.makedirs(output_dir)

# Download the folder
# 'remaining=True' helps if the download is interrupted
# 'use_cookies=False' works for publicly shared links
gdown.download_folder(url, output=output_dir, quiet=False, use_cookies=False)

print(f"Download complete! Files are in: {os.path.abspath(output_dir)}")