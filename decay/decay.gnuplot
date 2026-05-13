set terminal qt size 900,900

set datafile separator ","
plot "./N_10_decay.csv" u 1:4 w l lw 2,\
"./N_100_decay.csv"     u 1:4 w l lw 2,\
"./N_1000_decay.csv"    u 1:4 w l lw 2,\
"./N_10000_decay.csv"   u 1:4 w l lw 2,\
"./N_100000_decay.csv"  u 1:4 w l lw 2,\
