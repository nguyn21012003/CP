set terminal qt
set datafile separator ","

plot "./Pulse.csv" u 1:1 w l lw 2
