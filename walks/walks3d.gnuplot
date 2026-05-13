set terminal qt size 900,900

set datafile separator ","


set grid
splot   "./walks1.csv"  u 1:2:3 w l lw 1 notitle,\
        "./walks2.csv"  u 1:2:3 w l lw 1 notitle,\
        "./walks3.csv"  u 1:2:3 w l lw 1 notitle,\
        "./walks4.csv"  u 1:2:3 w l lw 1 notitle,\
        "./walks5.csv"  u 1:2:3 w l lw 1 notitle,\
        "./walks6.csv"  u 1:2:3 w l lw 1 notitle,\
        "./walks7.csv"  u 1:2:3 w l lw 1 notitle,\
        "./walks8.csv"  u 1:2:3 w l lw 1 notitle,\
        "./walks9.csv"  u 1:2:3 w l lw 1 notitle,\
        "./walks10.csv" u 1:2:3 w l lw 1 notitle,\
