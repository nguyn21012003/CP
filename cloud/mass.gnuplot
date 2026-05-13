set terminal qt size 900,900
set datafile separator ","

set xrange [0:100]
set ylabel "mass (A.U)" font "CMU Serif,20"
set xlabel "number particle" font "CMU Serif,20"


plot "./cloud_10.csv" u 1:5 w l lw 2,\
     "./cloud_100.csv" u 1:5 w l lw 2,\
     "./cloud_1000.csv" u 1:5 w l lw 2,\
     "./cloud_10000.csv" u 1:5 w l lw 2,\
     "./cloud_100000.csv" u 1:5 w l lw 2,\
     "./cloud_1000000.csv" u 1:5 w l lw 2,\
