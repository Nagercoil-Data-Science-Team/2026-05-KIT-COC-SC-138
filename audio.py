import numpy as np
import matplotlib.pyplot as plt
plt.rcParams['font.family'] = 'Times New Roman'
plt.rcParams['font.size'] = 18
plt.rcParams['font.weight'] = 'bold'
# Step 1: Time axis (60 seconds)
time = np.arange(0, 61)

# Step 2: Generate realistic speaking rate
base_rate = 3.5  # average syllables/sec
noise = np.random.normal(0, 0.3, len(time))  # small variation

speaking_rate = base_rate + noise

# Step 3: Smooth the signal (moving average)
window_size = 5
smooth_rate = np.convolve(speaking_rate, np.ones(window_size)/window_size, mode='same')

# Step 4: Plot
plt.figure(figsize=(8,6))
plt.plot(time, smooth_rate,color='#612D53')

plt.title("Audio: Speaking Rate",fontweight='bold')
plt.xlabel("Time",fontweight='bold')
plt.ylabel("Syllables ",fontweight='bold')
plt.ylim(2, 5)

plt.savefig("audio_speaking_rate.png",dpi=800)
plt.show()