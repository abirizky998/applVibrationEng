import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

# importing CSV as df
df_levels = pd.read_csv('noise.csv', skiprows=34, nrows=31)
mapper = {"'Center Frequency'":'Center Frequency', 
         "'Sound Level'":'Sound Level', 
         "'Max Sound Level'":'Max Sound Level',
         "'Peak Sound Level'":'Peak Sound Level',
         "'Equivalent Sound Level'":'Equivalent Sound Level',
         "'Equivalent Sound Level Max'":'Equivalent Sound Level Max'}

df_levels = df_levels.rename(mapper, axis=1)

# unweighed noise (Z weighting)
fig, ax = plt.subplots(figsize=(10, 6))

x_cat = df_levels["Center Frequency"].astype(str) # cast as str because log
y_val = df_levels["Sound Level"]

ax.bar(x_cat, y_val)
ax.set_xlabel("Center Frequency (Hz)")
ax.set_ylabel("Sound Pressure Level (dB)")
ax.set_title("Unweighted Sound Pressure Level Measurement")

plt.xticks(rotation=90) 
plt.grid(axis='y', linestyle='--', alpha=0.7)
plt.tight_layout()
plt.show()

# A-weighting
a_weighting_map = {
    10.0: -70.4, 12.5: -63.4, 16.0: -56.7, 20.0: -50.5, 25.0: -44.7, 31.5: -39.4,
    40.0: -34.6, 50.0: -30.2, 63.0: -26.2, 80.0: -22.5, 100.0: -19.1, 125.0: -16.1,
    160.0: -13.4, 200.0: -10.9, 250.0: -8.6, 315.0: -6.6, 400.0: -4.8, 500.0: -3.2,
    630.0: -1.9, 800.0: -0.8, 1000.0: 0.0, 1250.0: 0.6, 1600.0: 1.0, 2000.0: 1.2,
    2500.0: 1.3, 3150.0: 1.2, 4000.0: 1.0, 5000.0: 0.5, 6300.0: -0.1, 8000.0: -1.1,
    10000.0: -2.5, 12500.0: -4.3, 16000.0: -6.6, 20000.0: -9.3
}

df_levels['Filter'] = df_levels['Center Frequency'].map(a_weighting_map)
df_levels['Sound Level (dBA)'] = df_levels['Sound Level'] +  df_levels['Filter']
print(df_levels.head(10))

# A-weighted noise
fig, ax = plt.subplots(figsize=(10, 6))

x_cat = df_levels["Center Frequency"].astype(str) # cast as str because log
y_val = df_levels["Sound Level (dBA)"]

ax.bar(x_cat, y_val)
ax.set_xlabel("Center Frequency (Hz)")
ax.set_ylabel("Sound Pressure Level (dBA)")
ax.set_title("A-weighted Sound Pressure Level Measurement")

plt.xticks(rotation=90) 
plt.grid(axis='y', linestyle='--', alpha=0.7)
plt.tight_layout()
plt.show()

# broadband, unweighted
intensity = 10 ** (df_levels['Sound Level'] / 10)
total_intensity = intensity.sum()
unweighted_broadband = 10 * np.log10(total_intensity)
# print("Intensity values", intensity)
print("Unweighted broadband", unweighted_broadband)

# broadband, A-weighed
intensity = 10 ** (df_levels['Sound Level (dBA)'] / 10)
total_intensity = intensity.sum()
unweighted_broadband = 10 * np.log10(total_intensity)
# print("Intensity values", intensity)
print("A-weighed broadband", unweighted_broadband)

# octave band, based on Z weighting (unweighted) measurements
freqs_list = df_levels['Center Frequency'][1:]
intensity = 10 ** (df_levels['Sound Level'][1:] / 10)

frequency_group = []
intensity_list = []
for i in range(2,len(freqs_list),3): # start from index 2, every 3 datapoints
    frequency_group.append(freqs_list.iloc[i-1])
    intensity_list.append(intensity.iloc[i-2:i+1].sum())

octave_band = pd.DataFrame([frequency_group, (10 * np.log10(intensity_list))]).T

mapper = {0:"Frequency Band", 1:"SPL"}
octave_band = octave_band.rename(mapper, axis=1)
keep_freq = [63,125,250,500,1000,2000,5000,1000]
print(octave_band)

# octave band plot - unweighted
fig, ax = plt.subplots(figsize=(10, 6))

x_cat = octave_band['Frequency Band'].astype(str) # cast as str because log
y_val = octave_band['SPL']

ax.bar(x_cat, y_val)

ax.set_xlabel("Frequency Band (Hz)")
ax.set_ylabel("Sound Level (dB)")
ax.set_title("Unweighted Octave Band Sound Level Measurement")

plt.xticks(rotation=90) 

plt.grid(axis='y', linestyle='--', alpha=0.7)
plt.tight_layout()
plt.show()

# octave band, based on A weighting measurements
freqs_list = df_levels['Center Frequency'][1:]
intensity_dBA = 10 ** (df_levels['Sound Level (dBA)'][1:] / 10)

frequency_group = []
intensity_list_dBA = []
for i in range(2,len(freqs_list),3): # start from index 2, every 3 datapoints
    frequency_group.append(freqs_list.iloc[i-1])
    intensity_list_dBA.append(intensity_dBA.iloc[i-2:i+1].sum())

octave_band_dBA = pd.DataFrame([frequency_group, (10 * np.log10(intensity_list_dBA))]).T

mapper = {0:"Frequency Band", 1:"SPL"}
octave_band_dBA = octave_band_dBA.rename(mapper, axis=1)
print(octave_band_dBA)

# octave band plot based on A weighting measurements
fig, ax = plt.subplots(figsize=(10, 6))

x_cat = octave_band_dBA['Frequency Band'].astype(str) # cast as str because log
y_val = octave_band_dBA['SPL']

ax.bar(x_cat, y_val)

ax.set_xlabel("Frequency Band (Hz)")
ax.set_ylabel("Sound Level (dBA)")
ax.set_title("A-Weighted Octave Band Sound Level Measurement")

plt.xticks(rotation=90) 

plt.grid(axis='y', linestyle='--', alpha=0.7)
plt.tight_layout()
plt.show()