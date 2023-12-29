from scipy.io import wavfile
import os
import numpy as np
from pylab import *
import math
from ipywidgets import *

data = []

#read files from train folder to load data

for i in range(1, 2):       #default change to 92
    
    file_name_K = str(i).zfill(3) + '_K.wav'
    file_name_M = str(i).zfill(3) + '_M.wav'
    try:
        file_path = os.path.join("train", file_name_K)
        data.append(wavfile.read(file_path))
    except FileNotFoundError:
        pass
    try:
        file_path = os.path.join("train", file_name_M)     
        data.append(wavfile.read(file_path))
    except FileNotFoundError:
        pass
    
    #wyświetlanie danych dla sprawdzenia poprawności
    
    #time base
    length = data[i - 1][1].shape[0] / data[i - 1][0]
    print(f"{length = }s")
    print(f"Numbers of channels = {data[i - 1][1].shape[1]}")
    time = np.linspace(0., length, data[i - 1][1].shape[0])
    n = len(time)
    
    fig = plt.figure(figsize=(15, 10), dpi = 80)
    ax = fig.add_subplot(221)
    ax.plot(time, data[i - 1][1][:, 0], linestyle = '-')
    plt.title("1st channel signal in time base")
    ax.set_xlabel("Time[s]")
    ax.set_ylabel("A")
    
    ax = fig.add_subplot(222)
    ax.plot(time, data[i - 1][1][:, 1], linestyle = '-')
    plt.title("2nd channel signal in time base")
    ax.set_xlabel("Time[s]")
    ax.set_ylabel("A")

    
    #frequency base
    
    spectrum_one = np.fft.fft(data[i - 1][1][:, 0])
    spectrum_two = np.fft.fft(data[i - 1][1][:, 1])
    spectrum_one = np.abs(spectrum_one)
    spectrum_two = np.abs(spectrum_two)
    print(data[i-1][0])
    print(data[i - 1][1])
    print(data[i - 1])
    fft_freq = np.fft.fftfreq(data[i - 1].shape[0], length)[:n//2]
        
    ax = fig.add_subplot(223)
    stem(fft_freq, spectrum_one[:n//2])
    plt.title("1st channel spectrum")
    ax.set_xlabel("f [Hz]")

    ax = fig.add_subplot(224)
    stem(fft_freq, spectrum_two[:n//2])
    plt.title("2nd channel spectrum")
    ax.set_xlabel("f [Hz]")
    #plt.show()
    


