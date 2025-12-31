
import os
import zipfile
import shutil

# Create models directory
if not os.path.exists('models'):
    os.makedirs('models')

# Unzip LR_model.zip into models
with zipfile.ZipFile('LR_model.zip', 'r') as zip_ref:
    zip_ref.extractall('models')

# Move scaler.pkl to models
if os.path.exists('scaler.pkl'):
    shutil.move('scaler.pkl', 'models/scaler.pkl')

print("Setup complete.")
