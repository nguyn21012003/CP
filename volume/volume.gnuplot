set terminal qt size 900,900

set datafile separator ","

set xlabel "Step" font "CMU Serif,20"
set ylabel "Section (A.U)" font "CMU Serif,20"
set xtics font "CMU Serif,20"
set ytics font "CMU Serif,20"


plot "./inside_100.csv" u 1:5 w l lw 2,\
     "./inside_1000.csv" u 1:5 w l lw 2,\
     "./inside_10000.csv" u 1:5 w l lw 2,\
