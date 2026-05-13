set terminal qt
set datafile separator ","


plot "./LinAbsorp.csv" u 1:3 w l lw 2
