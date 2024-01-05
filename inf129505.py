from scipy.io import wavfile
import os
import numpy as np
from pylab import *
from ipywidgets import *
import sys

human_voice_range = [50, 290]
male_voice_range = [85, 155]
female_voice_range = [155, 220]
K = 5

def time_based_signal(rate, amplitudes):
    length = len(amplitudes) / rate
    time = np.linspace(0, length, len(amplitudes))
    return time

def freq_based_signal(time, amplitudes, rate):
    length = len(amplitudes) / rate
    n = len(time)
    frequencies = np.fft.fftfreq(time.shape[0], 1 / rate)[:n//2]
    spectrum = np.fft.fft(amplitudes)[:n // 2]
    spectrum = np.abs(spectrum) / n
    return frequencies, spectrum

def plot_signal(time, amplitude):
    fig = plt.figure(figsize=(15, 10), dpi = 80)
    ax = fig.add_subplot(111)
    ax.plot(time, amplitude, linestyle = '-')
    plt.title("signal in time base")
    ax.set_xlabel("Time[s]")
    ax.set_ylabel("A")
    plt.show()
    
def plot_spectrum_signal(freqs, spectrum):
    fig = plt.figure(figsize=(15, 10), dpi = 80)
    ax = fig.add_subplot(111)
    stem(freqs[:len(freqs)], spectrum[:len(freqs)])
    plt.title("spectrum")
    ax.set_xlabel("f [Hz]")
    plt.show()
    
def HPS(freqs, spectrum):
    
    modified_spectrums = []
    final_spectrum = [0] * len(spectrum)
    
    #iterate over how many elements to take
    for i in range(1, K + 1):
        
        #take every i-th element
        modified_spectrums.append(spectrum[0::i])
        #rpad with zeros
        pad_val = (0, len(spectrum) - len(modified_spectrums[-1]))
        modified_spectrums[-1] = np.pad(modified_spectrums[-1], pad_val, "constant", constant_values=(0))  
        
    #multiply spectrums 
    for i in range(len(final_spectrum)):
        multiplier = 1
        for j in range(len(modified_spectrums)):
            multiplier *= modified_spectrums[j][i]
        final_spectrum[i] = multiplier
        
    return final_spectrum

def limit_freqs(freqs, spectrum):
    i = 0
    j = len(freqs) - 1
    while freqs[i] < human_voice_range[0]:
        i+=1
    while freqs[j] > human_voice_range[1]:
        j-=1
    return freqs[i:j], spectrum[i:j]

def find_dominant_frequency(freqs, spectrum):
    ind = human_voice_range[0]
    combined_sum_for_freq = [0] * human_voice_range[1]
    
    for i in range(len(freqs)):
        if(int(freqs[i]) == ind):
            combined_sum_for_freq[ind] += spectrum[i]
        else:
            ind = int(freqs[i])
            combined_sum_for_freq[ind] += spectrum[i]

    return combined_sum_for_freq
                

if __name__ == "__main__":
    
    #read data
    directory = "train\\"
    
    mistake_matrix = [[0, 0], [0, 0]]
    real_predict = []
    
    #iterate over testing files
    if len(sys.argv) == 1:
        try:
            file_list = [f for f in os.listdir(directory) if f.endswith(".wav")]
            for file in file_list:
                samplerate, data = wavfile.read("train\\" + file)
                t = time_based_signal(samplerate, data)
                f, s = freq_based_signal(t, data, samplerate)
                #perform an algorithm
                final_spectrum = HPS(f, s)
                f, final_spectrum = limit_freqs(f, final_spectrum)
                
                #sum up each frequency   
                combined_sum_for_frequency = find_dominant_frequency(f, final_spectrum)
                combined_sum_for_frequency = np.array(combined_sum_for_frequency)
            
                res = []
                for i in range(1):
                    res.append(np.argmax(combined_sum_for_frequency))
                    combined_sum_for_frequency[res[-1]] = 0
                decision = np.mean(res)
                #print(f"{int(decision) = }")

                #mistake matrix generation
                if int(decision) in range(human_voice_range[0], male_voice_range[1]):
                    if "M" in file:
                        mistake_matrix[0][0] += 1
                        real_predict.append(('M', 'M'))
                    else:
                        mistake_matrix[1][0] += 1
                        real_predict.append(('K', 'M'))
                elif int(decision) in range(female_voice_range[0], human_voice_range[1]):
                    if "K" in file:
                        mistake_matrix[1][1] += 1
                        real_predict.append(('K', 'K'))
                    else:
                        mistake_matrix[0][1] += 1
                        real_predict.append(('M', 'K'))
            #print(f"{mistake_matrix = }")
            #accuracy calculation           
            accuracy = round((mistake_matrix[0][0] + mistake_matrix[1][1]) / sum(mistake_matrix) * 100, 2)
            i+=1
            print(f"{accuracy = }%")
        except:
            print("You need to put testing instances in folder 'train', that is located where this python file exists if you want to test accuracy!")
        
    #argument handling
    else:
        try:
            samplerate, data = wavfile.read(directory + sys.argv[1])
            t = time_based_signal(samplerate, data)
            f, s = freq_based_signal(t, data, samplerate)
            final_spectrum = HPS(f, s)
            f, final_spectrum = limit_freqs(f, final_spectrum)
            combined_sum_for_frequency = find_dominant_frequency(f, final_spectrum)
            combined_sum_for_frequency = np.array(combined_sum_for_frequency)
            res = []
            for i in range(1):
                res.append(np.argmax(combined_sum_for_frequency))
                combined_sum_for_frequency[res[-1]] = 0
            decision = np.mean(res)
            
            if decision in range(human_voice_range[0], male_voice_range[1]):
                print("M")
            else:
                print("K")
                
            plot_spectrum_signal(f, final_spectrum)
        except:
            print("No file passed as argument to test if voice recorded in it belongs to male or female! Remember it has to be in .wav format and located in the same directory as a python file.")
