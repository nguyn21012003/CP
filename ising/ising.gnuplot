set terminal qt size 900,900
set datafile separator ","
set ticslevel 0
set palette defined (-1 "blue", 1 "red") maxcolor 2


set xlabel "Time" font "CMU Serif,20"
set xtics font "CMU Serif,20"

set ylabel "Position" font "CMU Serif,20" offset -1,0
set ytics font "CMU Serif,20"

set view map

set cblabel "Spin" font "CMU Serif,20"
# set cbtics ("Down (-1)" -1, "Up (+1)" 1) font "CMU Serif,20"
unset cblabel
unset colorbox


splot "./ising.csv" using 1:2:3 with points pt 7 ps 1.0 lc palette notitle,\
# splot "./ising.csv" using 1:2:3 with pm3d lc palette

