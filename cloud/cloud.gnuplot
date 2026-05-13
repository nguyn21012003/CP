set terminal qt size 900,900
set datafile separator ","

set xlabel "x" font "CMU Serif,20"
set xtics font "CMU Serif,20"

set ylabel "y" font "CMU Serif,20"
set ytics font "CMU Serif,20"

set zlabel "z" font "CMU Serif,20"
set ztics font "CMU Serif,20"

splot "./cloud_1000.csv" u 2:3:4 w p pt 7 ps 0.5
