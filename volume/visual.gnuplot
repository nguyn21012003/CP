set terminal qt size 900,900

set datafile separator ","


set view equal xyz
set ticslevel 0
splot "./inside_10000.csv" u 2:3:4 w p pt 7 ps 1,\
      "./outside_10000.csv" u 2:3:4 w p pt 7 ps 1,\

