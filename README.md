# Mały projekt na przedmiot Komunikacja Człowiek-Komputer
## Plik main.ipynb
Jupyter notebook z wykonanymi zadaniami. Do kompletnej kompilacji potrzebny jest plik **spots.txt**.
## Plik inf129505.py
### Skrypt ten można wykonać na 2 sposoby.

* W pierwszym przypadku należy wykonać program bez podania żadnego argumentu. W tym przypadku program zadziała dla każdego pliku w folderu train, który jest podfolderem folderu, w którym znajduje się skrypt, i wyliczy % poprawnie odgatniętych płci.
* W drugim przypadku program jest wykonany w oparciu o 1 podany argument i wyświetli w terminalu literę 'K' lub 'M' zależnie czy wg algorytmu plik w formacie .wav zawiera wypowiedź kobiety czy mężczyzny. Plik należy umieścić w tym samym folderze co skrypt.

Za pomocą biblioteki scipy odczytuje wartości dźwięku, zakładając istnienie jednego kanału, które następnie są konwertowane z dziedziny czasu do dziedziny częstotliwości.
Na podstawie tego spektrum wykonywany jest algorytm HPS(Harmonic Product Spectrum), który przetwarza podane spektrum. Wartość współczynnika K w programie jest zmienialna i domyślnie wynosi **<font color="red">K = 5</font>**. Współczynnik ten odpowiedzialny jest za ilość razy jaką spektrum ma być ścieśniane.
W nastęnym kroku zakres częstotliwości jest ograniczony do zakresu ludzkiego głosu czyli: 50 - 290 Hz, po czym wyznaczana jest formant zerowy (f0). Na podstawie wartości częstotliwości f0, określane jest czy głos należy do kobiety (165 - 255 Hz) czy mężczyzny (85 - 155 Hz).
