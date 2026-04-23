Freq = fftfreq(len(time1),0.0001) # list of all possible frequencies given the times you used

print(np.max(Freq))

Fft = 2*fft(data1) # the FFT data (corresponding amplitudes)

plt.plot(Freq,np.abs(Fft)/len(time1),label="FFT")
plt.xlabel("frequency")
plt.ylabel("relative amplitude")
plt.xlim(0,5000)
plt.legend()

plt.show()