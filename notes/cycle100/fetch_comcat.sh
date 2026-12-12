#!/bin/bash
# global M>=4.5 yearly, and southern California ci M>=2.5 yearly
for y in $(seq 2000 2025); do
  curl -sS -o glob_$y.csv "https://earthquake.usgs.gov/fdsnws/event/1/query?format=csv&starttime=$y-01-01&endtime=$((y+1))-01-01&minmagnitude=4.5&orderby=time-asc"
  curl -sS -o ci_$y.csv "https://earthquake.usgs.gov/fdsnws/event/1/query?format=csv&starttime=$y-01-01&endtime=$((y+1))-01-01&minmagnitude=2.5&minlatitude=32&maxlatitude=37&minlongitude=-121&maxlongitude=-114&orderby=time-asc"
done
echo done
